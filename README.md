# LOCAL_MASTAN — Offline Banglish AI Agent

"Offline Banglish AI Operator — Not just chatbot, action machine."

LOCAL_MASTAN is a fully offline AI agent that runs on Windows with native Banglish (Bengali + English mix) support. It connects to a local LLM via Ollama and can perform real actions on your computer — read/write files, run commands, and remember things.

## 📁 Project Structure (20+ Files)

```
local_mastan/
├── main.py                 ← Entry point (GUI / CLI / Check mode)
├── requirements.txt        ← pip install -r requirements.txt
├── README.md               ← Full documentation + build guide
│
├── core/
│   ├── __init__.py
│   ├── llm_connector.py    ← Ollama API (generate, chat, stream, model management)
│   └── agent.py            ← ReAct Agent Brain (plan → execute → self-correct)
│
├── tools/
│   ├── __init__.py
│   └── manager.py          ← 8 Tools (read/write/append file, list_dir, run_command, etc.)
│
├── memory/
│   ├── __init__.py
│   └── memory.py           ← JSON Memory (facts, conversations, preferences)
│
├── gui/
│   ├── __init__.py
│   └── main_window.py      ← PyQt5 Dark Theme GUI (chat bubbles, status bar, tray)
│
├── utils/
│   ├── __init__.py
│   └── banglish.py         ← 80+ Banglish word mapping + inline annotation
│
├── config/
│   ├── __init__.py
│   └── prompts.py          ← Master system prompt + templates + few-shot examples
│
├── build/
│   ├── spec.py             ← PyInstaller spec (.exe বানানোর জন্য)
│   └── setup.iss           ← Inno Setup script (Windows installer)
│
└── scripts/
    ├── build.bat           ← One-click build script
    └── setup_ollama.bat    ← Ollama setup helper
└── assets/                 ← Icons, images
```

## 🔥 Upgrades from Original Plan

| Original Plan           | Implementation                                                                 |
|-------------------------|--------------------------------------------------------------------------------|
| Simple `ask_llm()`      | Full `LLMConnector` class — generate, chat, stream, model switching, health check |
| Basic `agent_loop()`    | ReAct-style loop with **self-correction** (3 retries), planning, tool parsing  |
| Simple tool functions   | `ToolManager` with **8 tools**, safety checks, blocked dangerous commands      |
| Basic memory            | `MemorySystem` — facts, conversations, preferences, search, cleanup, stats     |
| Simple replace          | 80+ Banglish dictionary + inline annotation `[meaning]` + question/greeting detection |
| Minimal PyQt            | Full dark theme GUI — chat bubbles, status bar, tray icon, streaming-ready     |
| Just `pyinstaller` command | Spec file + Inno Setup script + build.bat                                      |

## 🚀 How to Run

```bash
# Step 1: Ollama install + model download
ollama serve
ollama pull mistral

# Step 2: Dependencies install
cd local_mastan
pip install -r requirements.txt

# Step 3: Run!
python main.py          # GUI mode
python main.py --cli    # CLI mode
python main.py --check  # Check Ollama status
```

## 📦 Building .exe (Windows)

```bash
# Method 1: One-click
scripts\build.bat

# Method 2: Manual
pip install pyinstaller
pyinstaller build/spec.py
# → dist/local_mastan.exe will be created!
```

## Creating Windows Installer (.exe)

1.  Install [Inno Setup](https://jrsoftware.org/isinfo.php)
2.  Open `build/setup.iss` in Inno Setup
3.  Click "Compile" (Ctrl+F9)
4.  Output: `build/installer_output/LOCAL_MASTAN_Setup_v1.0.0.exe`

## Features

*   **Fully Offline** — No internet required after setup. Everything runs locally.
*   **Banglish-First** — Understands and responds in Banglish (Bangla + English mix).
*   **Action-Oriented** — Not just a chatbot. Can read files, write files, run commands.
*   **Memory System** — Remembers your conversations and important facts.
*   **Dark Theme GUI** — Clean PyQt5 interface with dark mode.
*   **CLI Mode** — Also works as a command-line tool.
*   **Windows Ready** — Build as .exe or .msi installer.

## Architecture

```text
[GUI (PyQt5)]
   |
[Controller Layer]
   |
[Agent Core]
   |-- Planner (decides what to do)
   |-- Executor (runs the tools)
   |-- Memory (remembers context)
   |-- Tool Manager (manages available tools)
   |
[LLM Interface (Ollama API)]
   |
[Local Model (Mistral / Phi-3)]
```

## Prerequisites

*   [Python 3.9+](https://www.python.org/downloads/)
*   [Ollama](https://ollama.com/)
*   **Mistral Model** — After installing Ollama, run:
    ```bash
    ollama pull mistral
    ```

## Quick Start

1.  **Setup**
    ```bash
    # Clone or download this project
    cd local_mastan

    # Install Python dependencies
    pip install -r requirements.txt
    ```
2.  **Start Ollama**
    ```bash
    ollama serve
    ```
3.  **Run LOCAL_MASTAN**
    *   **GUI Mode:**
        ```bash
        python main.py
        ```
    *   **CLI Mode:**
        ```bash
        python main.py --cli
        ```
    *   **Check Ollama Status:**
        ```bash
        python main.py --check
        ```

## Usage Examples

| You Say                               | LOCAL_MASTAN Does                                  |
|---------------------------------------|----------------------------------------------------|
| "desktop e ki ki file ase?"           | Lists files on your Desktop                        |
| "notun ekta folder bana project naam e" | Creates a "project" folder                         |
| "data.txt file ta poro"               | Reads and shows the file content                   |
| "amake ekta python script likhe dao"  | Writes a Python script                             |
| "kisu korte hobe but ki korbo bujhtesi na" | Suggests what you can do                           |
| "current directory ta dekhao"         | Shows current working directory                    |
| "system er info dao"                  | Shows OS and system information                    |

### CLI Commands

*   `quit`, `exit`, `bye` — Exit the program
*   `status`, `/status` — Show agent status
*   `clear`, `/clear` — Clear the screen

## Configuration

### Switching Models

LOCAL_MASTAN works with any Ollama model. Try:

```bash
# Smaller, faster model
ollama pull phi3

# Or mistral (default)
ollama pull mistral
```
Then set it in the code or pass `--model phi3` when running.

### Memory Location

All memory files are stored in:

```text
C:\Users\<YourName>\.local_mastan\
├── memory.json         # Stored facts
├── conversations.json  # Chat history
└── preferences.json    # User preferences
```

## Troubleshooting

| Problem                     | Solution                                         |
|-----------------------------|--------------------------------------------------|
| "Ollama: Disconnected"      | Start Ollama: `ollama serve`                     |
| "Model not found"           | Pull the model: `ollama pull mistral`            |
| PyInstaller fails           | Make sure all dependencies are installed         |
| GUI not showing             | Try: `python main.py --cli` for CLI mode         |
| Slow responses              | Try a smaller model like `phi3`                  |
| Banglish not understood     | The preprocessor helps, but small models may struggle |

## Tech Stack

*   Python 3.9+ — Core language
*   PyQt5 — GUI framework
*   Ollama — Local LLM runtime
*   Mistral / Phi-3 — Language models
*   PyInstaller — .exe packaging
*   Inno Setup — Windows installer

## License

[MIT License](https://opensource.org/licenses/MIT) — Use it, modify it, share it.

Built with attitude. Runs offline. Speaks Banglish.
