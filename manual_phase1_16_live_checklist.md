# Phase 1-16 Live Interactive Verification Sheet

Use this sheet for checks that cannot be fully validated in headless automation.

## Run Instructions
1. Start JARVIS normally in your preferred mode.
2. Execute each test in order.
3. Mark Result as PASS or FAIL.
4. If FAIL, add brief notes in the Failure Notes column.

## 1) Voice System
| ID | Test | Command / Action | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| V1 | Wake word | Say JARVIS | Replies Yes once |  |  |
| V2 | Stop command | Say JARVIS stop during speech | Speech stops immediately |  |  |
| V3 | Quiet command | Say JARVIS quiet | Same behavior as stop |  |  |
| V4 | Overlap guard | Say JARVIS rapidly twice | No overlapping dual response |  |  |
| V5 | STT quality | Speak arbitrary sentence | Correct transcript intent |  |  |
| V6 | TTS continuity | Ask for long reply | No major inter-sentence gaps |  |  |
| V7 | Urdu mode | Say urdu mein bolo | Urdu voice/profile applies |  |  |
| V8 | Voice switch | change voice to british | Different voice persona used |  |  |

## 2) App Control and AppleScript
| ID | Test | Command | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| A1 | Open Chrome | open chrome | Chrome opens quickly |  |  |
| A2 | Open Maps | open maps | Maps opens |  |  |
| A3 | Search web | open chrome and search for AI news | Chrome opens and searches |  |  |
| A4 | Open URL | open github.com | URL opens in Chrome |  |  |
| A5 | Close app | close spotify | Spotify closes |  |  |
| A6 | Spotify play | play spotify | Playback starts/resumes |  |  |
| A7 | Spotify next | next song | Next track plays |  |  |
| A8 | Spotify search | play Blinding Lights on Spotify | Finds and plays track |  |  |
| A9 | Volume | set volume to 50 | Output volume changes |  |  |
| A10 | Screenshot | take a screenshot | Screenshot file created |  |  |
| A11 | Lock screen | lock my screen | Screen locks |  |  |

## 3) System and Status
| ID | Test | Command | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| S1 | System status | system status | CPU/RAM/Disk/Battery shown |  |  |
| S2 | Battery report | battery report | Delta since startup shown |  |  |
| S3 | Weather | weather in Lahore | Live weather returned |  |  |
| S4 | WiFi | wifi status | SSID or not connected shown |  |  |
| S5 | Memory stats | memory stats | L0/L1/HSL status shown |  |  |

## 4) Web and Research
| ID | Test | Command | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| W1 | Web search | search for latest AI news | Search results summarized |  |  |
| W2 | Deep research | research quantum computing deeply | Rich 300-500 word answer |  |  |
| W3 | Overnight digest | Leave idle overnight | Digest file written in research_output |  |  |

## 5) File and Code
| ID | Test | Command | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| F1 | List files | list files on desktop | Desktop files listed |  |  |
| F2 | Read file | read ~/Desktop/notes.txt | Content read/summarized |  |  |
| F3 | PDF summary | summarize ~/Desktop/paper.pdf | Key point summary |  |  |
| F4 | Code review | fix the code in main.py | Bugs + fixes suggested |  |  |
| F5 | Run code | write code to calculate fibonacci | Executes and returns output |  |  |
| F6 | Error watcher | Add syntax error in python file | Alert appears within target window |  |  |

## 6) Memory System
| ID | Test | Command / Action | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| M1 | L0 recall | Ask, restart, ask do you remember | Relevant context recalled |  |  |
| M2 | L1 compress | compress today | Digest entry created |  |  |
| M3 | L3 facts | what do you know about me | Stable facts returned |  |  |
| M4 | L4 dashboard | behavioral dashboard | Behavioral profile displayed |  |  |
| M5 | Yesterday digest | what did I work on yesterday | L1 yesterday summary |  |  |

## 7) Messaging and Productivity
| ID | Test | Command | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| P1 | iMessage | send message to contact saying hello | Message sent |  |  |
| P2 | Reminder | remind me to study at 8pm | Reminder created |  |  |
| P3 | Note | create a note about my project idea | Note created |  |  |
| P4 | Calendar list | what's on my calendar today | Events listed |  |  |
| P5 | Calendar create | create a calendar event called standup tomorrow at 9am | Event created |  |  |

## 8) Camera and Vision
| ID | Test | Command / Action | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| C1 | Camera look | what do you see | Faces/hands described |  |  |
| C2 | Object detect | Hold object, ask what is this | Object identified |  |  |
| C3 | Face learn | learn my face | Face saved |  |  |
| C4 | Face recognize | who do you see | Learned name returned |  |  |
| C5 | Screen read | what's on my screen | Semantic summary returned |  |  |

## 9) HSL and Proactive
| ID | Test | Action | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| H1 | Frustration signal | Work with visible errors | Frustration score increases |  |  |
| H2 | Break prompt | Work continuously 60+ min | Break suggestion appears |  |  |
| H3 | Error help | Keep error visible for several min | Proactive debug offer appears |  |  |
| H4 | Threshold adapt | Say too much interrupting | Future interruption rate drops |  |  |
| H5 | Calibration | Continue interactions | Calibration question appears periodically |  |  |

## 10) MCP Servers
| ID | Test | Command | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| Q1 | GitHub MCP | list my github repos | Repo list returned |  |  |
| Q2 | Notion MCP | search my notion for JARVIS notes | Notion results returned |  |  |
| Q3 | File MCP | read file via MCP | Content returned |  |  |
| Q4 | SQLite MCP | create goals table in sqlite | Table created |  |  |

## 11) Phase 16 Features
| ID | Test | Command / Action | Expected | Result | Failure Notes |
|---|---|---|---|---|---|
| X1 | Task chain | when I finish coding, commit to git | Chain created and triggerable |  |  |
| X2 | Social memory | Ali texted me | Social graph updates |  |  |
| X3 | Routine learning | Repeat daily usage pattern | Predictive action appears after confidence |  |  |
| X4 | Model routing | fix code vs open chrome | Different routing behavior by intent |  |  |
| X5 | Email intelligence | Connected Gmail, wait cycle | Email pattern updates appear |  |  |

## Failure Summary Template
- Total failures:
- Critical failures:
- Moderate failures:
- Low priority failures:

## Recommended Triage Order
1. Voice and stop safety issues
2. Intent routing mismatches
3. Automation side-effect commands
4. Memory and long-horizon features
5. External integrations and MCP
