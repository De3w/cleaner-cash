# 🧹 FiveM Anti-Lag Cleaner

A simple GUI application to clean FiveM cache files and improve game performance.

## Features

- 🚀 Clean FiveM cache, logs, and crash files
- 📁 Optional data folder cleaning
- 💾 Shows cleaned file size
- 🎨 Modern dark theme GUI
- 🔧 Easy to use interface

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/cleaner-cash.git
cd cleaner-cash
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python cleaner.py
```

## Usage

1. Launch the application
2. Check "Include 'data' folder" if you want to clean the data folder as well
3. Click "Clean Now" to start cleaning
4. The application will show how much space was freed

## What it cleans

- **Cache folder**: Temporary files that can be safely deleted
- **Logs folder**: Old log files
- **Crashes folder**: Crash dump files
- **Data folder** (optional): Additional data files
- **Temp folder**: System temporary files

## Requirements

- Python 3.7+
- Windows OS
- FiveM installed

## Building Executable

To build an executable file:

1. Install PyInstaller:
```bash
pip install pyinstaller
```

2. Build the executable:
```bash
pyinstaller cleaner.spec
```

The executable will be created in the `dist` folder.

## Disclaimer

This tool cleans cache and temporary files from FiveM. While generally safe, always backup important data before using. Use at your own risk.

## License

This project is open source and available under the MIT License.