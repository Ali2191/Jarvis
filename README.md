# JARVIS

A voice assistant for the desktop that tries to understand what you are doing before it speaks.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Status: archived prototype](https://img.shields.io/badge/status-archived%20prototype-lightgrey)

> **An experiment from April 2026, no longer developed.** The code is here to read and learn from. It was written on one Mac and has not been tested anywhere else.

## The idea

Voice assistants react to commands and know nothing about the moment they interrupt. JARVIS keeps a small model of you (which app is open, whether an error is on screen, how focused or frustrated you seem) and uses it to decide whether to speak, wait or help. The code calls it the Human State Layer.

## What is in it

- **Voice:** a wake word, speech recognition with Whisper, spoken answers, several languages.
- **Screen and camera:** reads what is on screen, notices errors, recognises faces you enrol.
- **Memory in layers:** today, this week, and lasting facts are stored separately, so a passing detail is not treated like a lifelong preference.
- **Agents:** a planner, a research agent and a graph that shares work between them.
- **Tools:** connects to MCP servers for files, GitHub, Notion, Slack, web search and more.
- **Several devices:** shares state between a Mac, a Raspberry Pi and a phone.

How the parts fit together: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Running it

Expect to fix things along the way. You need Python 3.11, a microphone and a [Groq](https://console.groq.com) API key.

```sh
git clone https://github.com/Ali2191/Jarvis.git
cd Jarvis
brew install portaudio ffmpeg tesseract cmake
python3.11 -m venv venv && source venv/bin/activate
pip install -r requirements.txt ddgs
cp .env.example .env      # add your Groq key
python jarvis.py
```

macOS will ask for microphone, camera, screen recording and accessibility access.

> JARVIS can see your screen, use your camera, and control your keyboard and mouse. Some of what it sees goes to the AI providers you configure. Read the code before you give it access.

## Project layout

```
jarvis.py           main program: listening, commands, speech
jarvis_agents.py    entry point for the agents
jarvis_mcp.py       entry point for MCP tools
jarvis_whatsapp.py  WhatsApp bridge
core/
  sensing/          face, language, emotion, screen
  memory/           the memory layers
  orchestration/    model choice, goals, shared state
  agents/           planners and agent graph
  execution/        long tasks, speech output
  mcp/              MCP client
  platforms/        GitHub, Home Assistant, hotkeys
config/             MCP servers and startup settings
training/           experiments in training a small model
deploy/             Raspberry Pi service
docs/               design and development notes
```

The `test_phase*.py` files check features as they were built. They contain paths from the original machine and need editing before they run.

## Third-party model

`MobileNetSSD_deploy.*` is a third-party object detection model and keeps its own licence.

## License

[MIT](LICENSE), for the code written for this project.
