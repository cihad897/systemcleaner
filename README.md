# 🛡️ System Shield

A desktop security scanner and system cleaner built with Python and Tkinter.

**Purpose:** Scan your computer for suspicious ports, processes, startup programs, and clean temporary files.

## ✨ Features

- 🔍 **Quick scan** — Scan for RAT ports, suspicious processes, and startup programs
- 🧹 **Temp cleaner** — Remove temporary files to free up disk space
- 🚀 **Startup analyzer** — List all programs that run at system startup
- 🔌 **Port monitor** — Detect known malicious ports (NetBus, BackOrifice, SubSeven, etc.)
- ⚠️ **Process scanner** — Identify potentially dangerous running processes
- 🖥️ **Desktop GUI** — Clean, dark-themed interface (no browser needed)

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python** | Core logic |
| **Tkinter** | Desktop GUI framework |
| **psutil** | System monitoring |
| **threading** | Background scanning |

## 🚀 Quick Start

```bash
# Install dependencies
pip install psutil

# Run the application
python app.py