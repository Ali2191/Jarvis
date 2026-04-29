"""
training/reasoning_distillation.py - Phase 17
Reasoning distillation: fine-tune local model on HOW to reason,
not just what to answer.
Based on o3/o3-mini approach: train on chain-of-thought traces.
Output: a local model that reasons systematically before answering.
"""

import json
from pathlib import Path
from datetime import datetime

OUT_DIR = Path("training/reasoning_data")
OUT_DIR.mkdir(exist_ok=True)

# Reasoning trace templates - these teach the model the reasoning FORMAT
REASONING_TEMPLATES = [
    {
        "prompt": "Should I open Chrome or Safari for a quick search?",
        "thinking": (
            "<think>\n"
            "The user wants a quick search. Key factors:\n"
            "1. Chrome has better extension support and sync\n"
            "2. Safari is faster on Mac due to Metal optimization\n"
            "3. 'Quick search' implies speed is priority\n"
            "4. User's world model shows Chrome is more frequently used\n"
            "Decision: Ask which they prefer, but lean Safari for speed\n"
            "</think>"
        ),
        "answer": "Safari is faster on Mac for a quick search. Chrome if you need your bookmarks.",
    },
    {
        "prompt": "My code has a TypeError on line 47, what do I do?",
        "thinking": (
            "<think>\n"
            "TypeError diagnosis requires:\n"
            "1. What operation is on line 47? (need the code)\n"
            "2. Common TypeErrors: wrong type passed to function, \n"
            "   string/int mismatch, None where object expected\n"
            "3. User is frustrated (error + specific line = working fast)\n"
            "4. Best response: ask for the specific line + error message\n"
            "5. Keep response short - they're in debug mode\n"
            "</think>"
        ),
        "answer": "What's the error message and what's on line 47? I'll find it fast.",
    },
    {
        "prompt": "Research quantum computing for me",
        "thinking": (
            "<think>\n"
            "This is a deep_research intent. Routing decision:\n"
            "1. Complexity: high -> use CLOUD_SMART tier (Claude)\n"
            "2. Scope: 'quantum computing' is broad -> need to clarify depth\n"
            "3. User's history: they prefer technical explanations\n"
            "4. Should I ask for a specific angle or go broad first?\n"
            "5. Broad first with offer to dive deeper = better UX\n"
            "Action: deep_research('quantum computing'), max_tokens=900\n"
            "</think>"
        ),
        "answer": "Running deep research on quantum computing. I'll give you the full picture.",
    },
]


def generate_training_data_from_logs(memory_stack) -> list:
    """Generate reasoning traces from real JARVIS interaction logs."""
    dataset = list(REASONING_TEMPLATES)  # Start with templates

    # Pull from L1 digests to create domain-specific reasoning examples
    try:
        c = memory_stack._l1.count()
        if c > 0:
            recent = memory_stack._l1.get(limit=min(20, c))
            for doc in recent["documents"]:
                data = json.loads(doc)
                worked_on = data.get("worked_on", "")
                if worked_on:
                    dataset.append(
                        {
                            "prompt": "What should I work on today?",
                            "thinking": (
                                f"<think>\n"
                                f"User's history shows: {worked_on}\n"
                                f"Left off at: {data.get('left_off_at', 'unknown')}\n"
                                f"Committed to: {data.get('committed_to', 'unknown')}\n"
                                f"Best response: remind them of commitment, offer to continue\n"
                                f"</think>"
                            ),
                            "answer": (
                                f"You committed to: {data.get('committed_to', 'unknown')}. "
                                f"Continue from: {data.get('left_off_at', 'where you left off')}."
                            ),
                        }
                    )
    except Exception as e:
        print(f"Reasoning data generation: {e}")

    return dataset


def save_dataset(dataset: list, path: str = None) -> str:
    if not path:
        path = str(OUT_DIR / f"reasoning_{datetime.now().strftime('%Y%m%d')}.jsonl")

    SYS = (
        "You are JARVIS. Before answering, think step by step inside <think> tags. "
        "Your thinking is systematic: identify the intent, consider constraints, "
        "check user context, then decide on the best action. "
        "After </think>, give a direct, concise response."
    )
    with open(path, "w") as f:
        for item in dataset:
            sample = {
                "messages": [
                    {"role": "system", "content": SYS},
                    {"role": "user", "content": item["prompt"]},
                    {
                        "role": "assistant",
                        "content": item["thinking"] + "\n" + item["answer"],
                    },
                ]
            }
            f.write(json.dumps(sample) + "\n")
    print(f"Reasoning dataset: {len(dataset)} samples -> {path}")
    return path


def create_reasoning_modelfile(base_model: str = "qwen2.5:7b") -> str:
    """Create Ollama Modelfile that enables chain-of-thought reasoning."""
    modelfile = f''' 
FROM {base_model}

SYSTEM """
You are JARVIS, Tony Stark's AI.
Before every non-trivial response, think step by step inside <think> tags:
- What is the user actually asking?
- What context from memory is relevant?
- What is the best action or response?
- Keep the actual response concise - max 2 sentences.
Never show the <think> block to the user unless they ask to see your reasoning.
Just give the clean answer after thinking.
"""

PARAMETER temperature 0.7
PARAMETER top_k 40
PARAMETER top_p 0.9
PARAMETER repeat_penalty 1.1
PARAMETER stop "</think>"
'''
    path = OUT_DIR / "Modelfile.reasoning"
    path.write_text(modelfile)
    print(f"Reasoning Modelfile: {path}")
    print("Run: ollama create jarvis-reasoning -f training/reasoning_data/Modelfile.reasoning")
    return str(path)


if __name__ == "__main__":
    dataset = REASONING_TEMPLATES
    save_dataset(dataset)
    create_reasoning_modelfile()
    print("\nNext steps:")
    print("1. ollama create jarvis-reasoning -f training/reasoning_data/Modelfile.reasoning")
    print("2. In jarvis.py: LOCAL_MODEL = 'jarvis-reasoning'")
    print("3. JARVIS will now think before answering")
