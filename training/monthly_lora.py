"""
training/monthly_lora.py -- Phase 16
Monthly L2-LoRA fine-tuning.
Bakes L3 facts and L4 behavioral profile into model weights.
Uses ICLR 2025 layer-freezing approach to prevent catastrophic forgetting.
"""

import json
import schedule
import threading
import time
import subprocess
from pathlib import Path
from datetime import datetime


def build_monthly_dataset(memory_stack, output_path: str = "training/monthly_dataset.jsonl"):
    """
    Build a training dataset from:
    - L3 facts (stable identity/preference data)
    - L4 behavioral profile
    - Best recent L2 arc summaries
    """
    SYS = """You are JARVIS, Tony Stark's personal AI.
You know this user deeply from months of interaction.
Apply: cognitive load theory, frustration cycles, growth mindset.
Max 2 sentences unless asked for detail."""

    # Inject L3 facts into system prompt
    l3_facts = memory_stack._get_recent_l3(10)
    if l3_facts:
        SYS += "\n\nKNOWN FACTS:\n" + "\n".join(f"- {f}" for f in l3_facts)

    # Inject L4 behavioral profile
    l4 = memory_stack.l4
    SYS += (
        f"\n\nUSER STYLE: {l4.preferred_response_length} responses, "
        f"{l4.preferred_explanation_style} explanations, "
        f"{l4.motivation_style} motivation."
    )

    # Build training samples
    samples = [
        {"messages": [{"role": "system", "content": SYS},
                      {"role": "user",   "content": "Hey JARVIS"},
                      {"role": "assistant", "content": "Sir. What do you need?"}]},
        {"messages": [{"role": "system", "content": SYS},
                      {"role": "user",   "content": "I'm stuck on this code"},
                      {"role": "assistant", "content": "That kind of stuck feeling is real. Share the error."}]},
    ]

    # Add L2 arc conversations
    l2_count = memory_stack._l2.count()
    if l2_count > 0:
        arcs = memory_stack._l2.get(limit=min(5, l2_count))
        for doc in arcs["documents"]:
            data = json.loads(doc)
            samples.append({
                "messages": [
                    {"role": "system", "content": SYS},
                    {"role": "user", "content": f"What have I been working on?"},
                    {"role": "assistant",
                     "content": f"{data.get('theme', 'Unknown')}: {data.get('summary', '')[:200]}"}
                ]
            })

    with open(output_path, "w") as f:
        for s in samples:
            f.write(json.dumps(s) + "\n")
    print(f"Monthly dataset: {len(samples)} samples -> {output_path}")
    return output_path


def run_monthly_lora(memory_stack):
    """Run monthly LoRA fine-tuning with layer freezing (ICLR 2025)."""
    print(f"Monthly LoRA run starting: {datetime.now()}")
    dataset_path = build_monthly_dataset(memory_stack)

    try:
        from unsloth import FastLanguageModel
        import torch
        from datasets import load_dataset
        from trl import SFTTrainer
        from transformers import TrainingArguments

        model, tokenizer = FastLanguageModel.from_pretrained(
            "unsloth/Qwen2.5-7B-Instruct",
            max_seq_length=2048,
            load_in_4bit=True
        )
        model = FastLanguageModel.get_peft_model(
            model, r=8,
            target_modules=["q_proj", "v_proj"],  # Only update attention
            lora_alpha=8, lora_dropout=0,
            bias="none", use_gradient_checkpointing=True
        )

        # ICLR 2025: Freeze bottom 40% of layers to prevent catastrophic forgetting
        total_layers = len(model.model.layers)
        freeze_count = int(total_layers * 0.4)
        for i in range(freeze_count):
            for param in model.model.layers[i].parameters():
                param.requires_grad = False
        print(f"Frozen bottom {freeze_count}/{total_layers} layers (ICLR 2025 approach)")

        ds = load_dataset("json", data_files=dataset_path, split="train")
        trainer = SFTTrainer(
            model=model, tokenizer=tokenizer,
            train_dataset=ds,
            dataset_text_field="messages",
            max_seq_length=2048,
            args=TrainingArguments(
                per_device_train_batch_size=1,
                gradient_accumulation_steps=4,
                num_train_epochs=2,
                learning_rate=1e-4,  # Lower LR for monthly update
                fp16=True,
                output_dir="training/monthly_lora",
                save_steps=100
            )
        )
        trainer.train()
        model.save_pretrained("training/monthly_lora/adapter")
        print("Monthly LoRA complete.")

    except ImportError:
        # Fallback: update Ollama Modelfile with current L3/L4 context
        SYS = open("training/lora_adapter/Modelfile").read() if Path("training/lora_adapter/Modelfile").exists() else "FROM qwen2.5:7b"
        l3_facts = memory_stack._get_recent_l3(5)
        if l3_facts:
            facts_text = "\n".join(f"- {f}" for f in l3_facts)
            updated_sys = SYS.replace(
                'SYSTEM """',
                f'SYSTEM """\nKNOWN FACTS ABOUT USER:\n{facts_text}\n'
            )
            Path("training/monthly_lora/Modelfile").parent.mkdir(exist_ok=True)
            Path("training/monthly_lora/Modelfile").write_text(updated_sys)
            subprocess.run(["ollama", "create", "jarvis-monthly", "-f", "training/monthly_lora/Modelfile"])
            print("Ollama Modelfile updated with current L3 facts.")


def start_monthly_scheduler(memory_stack):
    """Schedule monthly LoRA run on the first of each month at 3am."""
    last_run_key = {"value": ""}

    def _maybe_run_monthly():
        now = datetime.now()
        month_key = now.strftime("%Y-%m")
        if now.day == 1 and last_run_key["value"] != month_key:
            run_monthly_lora(memory_stack=memory_stack)
            last_run_key["value"] = month_key

    schedule.every().day.at("03:00").do(_maybe_run_monthly)

    def _run():
        while True:
            schedule.run_pending()
            time.sleep(3600)

    threading.Thread(target=_run, daemon=True).start()
    print("Monthly LoRA scheduler started (runs 1st of each month).")
