"""
training/train_lora.py
Fine-tune Qwen2.5:7b on JARVIS personality data.
Fallback: creates Ollama Modelfile if GPU/unsloth not available.
"""
import json
from pathlib import Path

OUT = Path("training/lora_adapter")
OUT.mkdir(parents=True, exist_ok=True)

SYS = """You are JARVIS, Tony Stark's AI. Direct, calm, intelligent.
Apply psychology: cognitive load theory, frustration cycles, growth mindset.
Max 2 sentences unless asked for detail. Never say 'Of course!' or 'Certainly!'."""

SAMPLES = [
    {"messages":[{"role":"system","content":SYS},{"role":"user","content":"Hey JARVIS"},{"role":"assistant","content":"Sir. What do you need?"}]},
    {"messages":[{"role":"system","content":SYS},{"role":"user","content":"This code is broken and I've been at it for an hour"},{"role":"assistant","content":"That kind of stuck feeling is real. Share the error and I'll find it."}]},
    {"messages":[{"role":"system","content":SYS},{"role":"user","content":"Open Chrome"},{"role":"assistant","content":"Chrome is open."}]},
    {"messages":[{"role":"system","content":SYS},{"role":"user","content":"What's the weather?"},{"role":"assistant","content":"Checking now."}]},
    {"messages":[{"role":"system","content":SYS},{"role":"user","content":"I failed again"},{"role":"assistant","content":"That's data, not defeat. What specifically broke?"}]},
]

def prepare():
    dp = OUT / "dataset.jsonl"
    with open(dp,"w") as f:
        for item in SAMPLES: f.write(json.dumps(item)+"\n")
    # Enrich with real memories
    try:
        import chromadb
        mem = chromadb.PersistentClient(path="./jarvis_memory").get_collection("conversations")
        all_ = mem.get()
        docs, metas = all_["documents"], all_["metadatas"]
        pairs = [{"role":m.get("role","user"),"content":d} for d,m in zip(docs,metas)]
        for i in range(0,len(pairs)-1,2):
            if pairs[i]["role"]=="user" and i+1<len(pairs) and pairs[i+1]["role"]=="assistant":
                with open(dp,"a") as f:
                    f.write(json.dumps({"messages":[{"role":"system","content":SYS},pairs[i],pairs[i+1]]})+"\n")
        print(f"Dataset: {dp} ({len(docs)//2+len(SAMPLES)} samples)")
    except Exception as e:
        print(f"Memory enrichment: {e}. Using sample data.")

def make_modelfile():
    """Ollama Modelfile - no GPU needed, runs on any Mac."""
    mf = OUT / "Modelfile"
    mf.write_text(f"FROM qwen2.5:7b\n\nSYSTEM \"\"\"\n{SYS}\n\"\"\"\n\nPARAMETER temperature 0.7\nPARAMETER top_k 40\nPARAMETER top_p 0.9\nPARAMETER repeat_penalty 1.1\n")
    print(f"Modelfile: {mf}")
    print("Run: ollama create jarvis-v14 -f training/lora_adapter/Modelfile")
    print("Then in jarvis.py: LOCAL_MODEL = 'jarvis-v14'")

def train():
    prepare()
    try:
        from unsloth import FastLanguageModel
        from trl import SFTTrainer
        from transformers import TrainingArguments
        from datasets import load_dataset
        model, tok = FastLanguageModel.from_pretrained("unsloth/Qwen2.5-7B-Instruct",max_seq_length=2048,load_in_4bit=True)
        model = FastLanguageModel.get_peft_model(model,r=16,target_modules=["q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj"],lora_alpha=16,lora_dropout=0,bias="none",use_gradient_checkpointing=True,random_state=42)
        ds = load_dataset("json",data_files=str(OUT/"dataset.jsonl"),split="train")
        SFTTrainer(model=model,tokenizer=tok,train_dataset=ds,dataset_text_field="messages",max_seq_length=2048,
            args=TrainingArguments(per_device_train_batch_size=2,gradient_accumulation_steps=4,num_train_epochs=3,learning_rate=2e-4,fp16=True,output_dir=str(OUT),save_steps=50,logging_steps=10)).train()
        model.save_pretrained(str(OUT/"jarvis_lora"));tok.save_pretrained(str(OUT/"jarvis_lora"))
        print(f"LoRA saved: {OUT/'jarvis_lora'}")
    except ImportError:
        print("Unsloth not available. Creating Ollama Modelfile instead.")
        make_modelfile()

if __name__=="__main__":
    train()
