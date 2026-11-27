# AI-Driven Operating System Resource Manager

An AI-driven operating system resource manager built with Python and machine learning. The project is designed to monitor and analyze CPU, RAM, and process utilization, predict system load using a Random Forest classifier, and provide an interactive dashboard with simulation-based performance evaluation.

## Features

- Real-time system monitoring with `psutil`
- CPU, RAM, and process utilization tracking
- Machine-learning-based system load prediction
- Resource-management and optimization components
- Interactive dashboard
- Simulation-based performance evaluation

## Project Structure

```text
AI-Driven-Operating-System-Resource-Manager/
├── dashboard/
├── data/
├── decision_engine/
├── features/
├── ml/
├── monitor/
├── optimizer/
├── simulation/
├── main.py
├── run_simulation.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3
- Git
- pip
- Visual Studio Code (recommended)

> Use a Python version supported by the packages listed in `requirements.txt`.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kunalkuranjekar/AI-Driven-Operating-System-Resource-Manager.git
```

### 2. Open the project directory

```bash
cd AI-Driven-Operating-System-Resource-Manager
```

### 3. Create a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
```

**Linux/macOS:**

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, run this for the current terminal session and then activate the environment again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```bat
.venv\Scripts\activate.bat
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 5. Install dependencies

Run this from the project root, with the virtual environment activated:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 6. Start the application

```bash
python main.py
```

Check the terminal output for the local address and any additional startup instructions. Open the displayed address in your browser if the application starts a web dashboard.

### 7. Run the simulation (optional)

To run the simulation script separately:

```bash
python run_simulation.py
```

Run this from the project root. The simulation may produce output or files depending on the project configuration.

## Running in Visual Studio Code

1. Open the cloned project folder in VS Code (`File` → `Open Folder`).
2. Open the integrated terminal (`Terminal` → `New Terminal`).
3. Follow the virtual-environment and dependency-installation steps above.
4. Run `python main.py` from the project root.

## Troubleshooting

- **`python` is not recognized:** Install Python and ensure it is added to your system `PATH`. On some Linux/macOS systems, use `python3` instead.
- **PowerShell blocks environment activation:** Use the process-scoped execution-policy command shown in Step 4, or activate through Command Prompt.
- **`ModuleNotFoundError`:** Confirm the virtual environment is activated and install dependencies again with `python -m pip install -r requirements.txt`.
- **Dashboard does not open:** Read the terminal output for the host, port, and any error messages. The dashboard URL depends on the application's configuration.

## Notes

- Run commands from the repository's root directory unless otherwise stated.
- Do not commit your virtual environment (`.venv/`) or machine-specific secrets.
- If you change project dependencies, update `requirements.txt`.

## Author

**Kunal Kuranjekar**
