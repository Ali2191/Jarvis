# Jarvis

JARVIS is a modular personal assistant built around a simple idea: every tool, memory layer, and agent should help it understand what you are doing right now, remember what matters later, and respond without getting in your way.

This README is written as a guide to the system rather than a parts list. It explains what problem each subsystem solves, how the pieces integrate, and why the repository is split across memory, orchestration, sensing, execution, and MCP layers.

## What JARVIS Is Trying To Solve

Traditional assistants usually fail in the same ways:

- They remember too little, so they forget context between sessions.
- They remember too much in one flat bucket, so they cannot tell a fleeting screen state from a lifelong preference.
- They react to tools, but do not understand the user’s current state well enough to decide when to speak.
- They can call external tools, but they do not carry a shared human context across those tool calls.
- They can route work to models or agents, but those agents do not always share the same memory and state model.

JARVIS is designed to solve those gaps with three ideas:

- A Human State Layer, or HSL, that represents your current emotional, cognitive, behavioral, and situational state.
- A layered memory stack that compresses raw interaction into short-term, tactical, lifelong, and behavioral memory.
- A tool-and-agent architecture that keeps MCP, skills, and sub-agents aligned with the same user context.

## How The System Works

A typical interaction flows like this:

1. JARVIS captures what you said, what is on screen, and any relevant device or task signals.
2. Those signals update the HSL so the runtime knows whether you are focused, frustrated, switching tasks, or stuck.
3. The request is matched against command handlers, skills, agent routes, or MCP tools.
4. The chosen subsystem acts, but it reads from the same HSL and memory layers, so its behavior stays grounded in your current context.
5. The result is spoken or displayed only when the interruption score says it is worth your attention.
6. Important outcomes are compressed into memory so the next session starts with better context than the last one.

The practical effect is that JARVIS is not just a command runner. It is trying to behave more like an assistant that stays aware of your work, your habits, and your current friction.

## The Human State Layer

The HSL is the core shared context object. It is the missing bridge between raw tool data and human-centered behavior.

In the current runtime, HSL tracks:

- Behavioral state: current screen context, active task type, whether the task changed, and whether an error is visible.
- Emotional state: dominant emotion, valence, arousal, and frustration score.
- Cognitive state: focus level, load, working-memory strain, and task completion rate.
- Personality snapshot: stable interaction tendencies such as openness, conscientiousness, and current mode.
- Situational context: idle time, session length, suggested action, and recency of the last intervention.

Every major perception layer writes into HSL, and every major action layer reads from it. That matters because MCP tools, screen parsing, agents, and speech all need the same answer to a simple question: what is happening to the user right now?

JARVIS uses HSL to decide things that normal MCP setups usually miss:

- Whether the user is in deep focus and should not be interrupted.
- Whether an error on screen is likely relevant to the current task.
- Whether the system should explain, wait, summarize, or intervene.
- Whether a tool response should be short, technical, calming, or deferred.

## Why The Memory Files Are Separate

The repository has several memory systems because different kinds of memory decay at different speeds and are useful for different kinds of decisions. A single flat database would blur those differences and make retrieval worse.

### L1 Through L4

The main long-term memory stack is the four-layer memory compression system in `core/memory/memory_stack.py`.

- L1 is the session and daily layer. It keeps raw conversations long enough to compress them into a short digest.
- L2 is the tactical layer. It turns many L1 digests into weekly or monthly project arcs and patterns.
- L3 is the lifelong layer. It stores stable facts that have been observed repeatedly and are likely to remain true.
- L4 is the behavioral layer. It is read-only and describes how you prefer to communicate, decide, and work.

This design matters because each layer supports a different question:

- L1 answers: what happened today?
- L2 answers: what pattern has been unfolding across days or weeks?
- L3 answers: what stable facts about the user should shape future behavior?
- L4 answers: how should JARVIS speak and intervene so it feels useful instead of generic?

### How The Layers Integrate

The memory stack is not isolated from the rest of the system.

- L1 digests preserve enough recent context to continue a task tomorrow.
- L2 arcs help the assistant see which projects are actually active and where momentum or stalls are happening.
- L3 facts are shared with HSL sync and orchestration so every device knows the stable user context.
- L4 calibration influences tone, explanation style, and how much detail JARVIS should give.
- The prompt builder pulls from multiple layers at once, so the model sees stable facts, current project context, yesterday’s unfinished work, and behavioral calibration together.

That is the main reason the repo has multiple memory files and directories. They are not duplicates. They are the same assistant remembering different time scales.

### Other Memory Systems

JARVIS also keeps specialized memory systems for different data types and behaviors.

- Continuum memory models immediate session context, hourly consolidation, and slow identity structure.
- Titan memory keeps surprising or semantically unusual events so rare but important moments are not lost.
- Multimodal memory stores screenshots, documents, text, and audio in one retrieval space so the assistant can link what it saw to what was said.
- Social memory tracks people, mention frequency, and sentiment over time.
- Goal and HTN storage keeps active goals and decomposed plans.
- World model state tracks apps, projects, files, and other environment knowledge.

The value of this architecture is that memory is not only for recall. It is also for behavior shaping, task resumption, and better interruption timing.

## HSL, MCP, And Why They Work Better Together

Most MCP integrations only answer: can the model call this tool?

JARVIS asks a richer question: should the tool be called now, on which device, and how should the result be framed for the human currently using it?

That is where HSL changes the interaction model.

- MCP gives JARVIS access to external capabilities such as files, GitHub, search, browser automation, databases, and note systems.
- HSL gives JARVIS the human context needed to use those tools well.
- The runtime injects shared state into tool-facing behavior so MCP calls are not detached from the user’s current task, frustration, or screen state.

In practice, this means JARVIS can do more than just fetch data. It can decide whether a GitHub action is useful now, whether a file read should be summarized or quoted, whether a browser tool should be used silently in the background, and whether the result should be spoken immediately or held until the user is ready.

That is the difference between a tool bridge and a human-aware tool bridge.

## Agents And Skills

JARVIS uses agents and skills for different jobs.

### Agents

Agents are for structured work that benefits from a separate worker with its own task focus. The agent graph in `core/agents/agent_graph.py` uses a message bus and task-specific sub-agents. Each agent gets its own slice of HSL so it can track what it is doing without losing the shared user context.

The higher-level MoA system in `core/agents/mixture_of_agents.py` uses multiple proposer models and an aggregator. This is useful when one response should combine personality, reasoning, and domain depth instead of relying on one model path.

JARVIS routes to agents when the task is better handled as a process than as a one-shot answer. Examples include research, code synthesis, planning, and summary work.

### Skills

Skills are reusable step chains. They are not the same as agents.

- A skill is a learned or predefined flow for a repeated task.
- An agent is a worker that can reason, synthesize, or coordinate.

Skills are useful when the assistant recognizes a repeated pattern, such as a morning routine, a code-commit flow, or another sequence you perform often. Agents are useful when the task needs reasoning, specialization, or background execution.

The skill layer and the agent layer work together:

- A repeated user request can become a skill.
- A complex task can be routed to an agent.
- A skill can invoke tools or trigger a worker.
- The result can be compressed back into memory so the pattern gets better over time.

## Persistent Tasks And Sleeping Agents

Some work should survive the current session. That is the role of persistent execution threads.

The persistent executor keeps long-horizon tasks alive across restarts or idle time. This is what lets JARVIS treat work as something that can continue later instead of something that must finish in one uninterrupted conversation.

This is useful for tasks such as:

- Overnight research.
- Multi-step code work.
- Follow-up reminders tied to a plan.
- Long-running synthesis or monitoring.

The practical problem solved here is session fragility. A good assistant should not forget a task just because the user closed the app or walked away.

## Face Recognition And Personal Identity

JARVIS can learn and recognize faces through `core/sensing/face_engine.py`.

The face engine stores local face records in `known_faces/faces.json` and uses learned encodings to identify a person from an image or camera frame.

This is useful because identity recognition changes the assistant’s behavior in a human way:

- It can greet a known person by name.
- It can distinguish enrolled identity from an unknown visitor.
- It can use that recognition as one of several signals inside the broader HSL and situational model.

Face recognition is not treated as a standalone gimmick. It is one more signal about who is present and whether the assistant should speak, greet, wait, or stay quiet.

## Screen Understanding And OmniParser

JARVIS does not just see pixels. It tries to understand what is on screen.

The screen pipeline in `core/sensing/omniparser_client.py` captures screenshots and then attempts semantic parsing. If OmniParser is available, JARVIS uses it to extract interactable elements, OCR text, and a semantic summary. If OmniParser is not installed, it falls back to OCR plus a language-model summary.

The important part is not just detection. It is interpretation.

Screen parsing feeds HSL with signals such as:

- What application or task the user appears to be working on.
- Whether a visible error is likely blocking progress.
- Whether the context has changed enough to count as a task transition.
- How long the user has stayed in the current screen context.

That lets JARVIS respond in between tasks in a more context-aware way. For example, if the screen shows an obvious coding error and the user is clearly stuck, the assistant can explain, suggest, or intervene. If the user is in deep focus and nothing meaningful changed, it can stay quiet.

The goal is to avoid the common assistant failure where the system speaks at the wrong time because it understands the tool output but not the human situation.

## When JARVIS Speaks

JARVIS is designed to speak sparingly and with intent.

The runtime has a dedicated speech path in `jarvis.py` that keeps wake-word handling muted while speech is playing, generates audio in chunks, and prevents overlapping playback. More importantly, the assistant uses HSL and an interruption scoring model before it decides whether to interrupt the user.

The interruption logic weighs factors such as:

- How urgent the issue is.
- Whether the message is relevant to the current task.
- How long the user has been idle.
- Whether the user is in a focused state.
- How recently JARVIS already interrupted.

That means JARVIS should speak when it helps, not just when it has something to say.

Examples:

- It should interrupt for a critical battery alert.
- It should speak up when a visible coding error is likely blocking you.
- It should stay quiet during deep work if the update is low value.
- It should give reassurance or clarification when frustration is high.

This is one of the places where HSL matters most. The assistant is not only judging the content of a message. It is judging whether the message is welcome at this moment.

## MCP, HSL, And Cross-Device Sync

JARVIS also uses HSL as a shared state for multi-device behavior.

The orchestration layer in `core/orchestration/hsl_orchestrator.py` and `core/agents/agent_sync.py` shares HSL, L3 facts, goal context, and device state across devices such as Mac, Pi, or phone.

This enables a more coherent experience across devices:

- The assistant can choose the best device for the task.
- Devices can share the user’s current state instead of behaving independently.
- A task started on one device can continue on another without losing the broader context.
- The same memory and state model can inform local tools and remote tools alike.

This is one more place where HSL improves over traditional MCP usage. Without a shared human state, tools know what they can do but not what the user is doing across devices.

## Repository Map

A few anchor points are worth knowing if you want to extend the system.

- `jarvis.py` is the main runtime, intent router, HSL loop, screen pipeline, and speech path.
- `core/memory/` contains the layered memory systems.
- `core/orchestration/` contains model routing, goal handling, world state, and HSL sync.
- `core/agents/` contains the agent graph, MoA, planning, and sync helpers.
- `core/sensing/` contains face recognition, language routing, emotion handling, and screen parsing.
- `core/execution/` contains persistent execution and TTS.
- `core/mcp/` contains the MCP client and server bootstrap logic.
- `memory_stack/` stores goals, HTN state, world model, sync snapshots, and compressed memory.
- `multimodal_memory/` stores embeddings, screenshots, and extracted documents.
- `execution_threads/` stores long-lived task state.

## Setup

### macOS

```bash
cd /Users/tayyab/Projects/jarvis
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python jarvis.py
```

Recommended system packages:

```bash
brew install portaudio ffmpeg tesseract cmake
xcode-select --install
```

### Windows

```powershell
cd C:\path\to\jarvis
py -3.11 -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python jarvis.py
```
