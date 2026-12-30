# 🕒 Analog Clock & 24-Hour Day Progress Dashboard (`timer.py`)

A real-time graphical desktop dashboard built with pure Python and the standard `turtle` module. It renders a continuously sweeping analog clock, a digital date/time display, and a visual 24-hour day progress bar on a dark-themed canvas.

---

## 📜 Copyright & Rights Notice

**Copyright © 2026 Li An Ming. All Rights Reserved.**

- **Author / Maintainer:** Li An Ming
- **Project Name:** Analog Clock & 24-Hour Day Progress Dashboard (`timer.py`)
- **Version:** 1.0.0
- **Created:** 2026
- **License:** MIT License (full terms included at the bottom of this file)

### Intellectual Property Rights
1. **Ownership:** The source code, design, documentation, and visual layout in this repository are the intellectual property of the author unless otherwise stated.
2. **Permitted Use:** You are granted the right to view, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the software under the terms of the MIT License.
3. **Attribution:** Redistributions of substantial portions of this code or documentation must retain the above copyright notice and the license terms below.
4. **No Warranty:** The software is provided "as is", without warranty of any kind, express or implied.
5. **Third-Party Rights:** This project uses only Python standard library modules (`turtle`, `math`, `time`, `datetime`) and does not include third-party assets or proprietary code.

---

## ✨ Features

- **Real-Time Analog Clock**
  - Smoothly sweeping hour, minute, and second hands (~20 FPS).
  - 60 tick marks around the dial with highlighted 5-minute intervals.
  - Standard 1–12 hour numerals.
- **Digital Date & Time**
  - Displays the current date and abbreviated weekday (`YYYY-MM-DD  Day`).
  - Displays the current 24-hour digital time (`HH:MM:SS`).
- **24-Hour Day Progress Bar**
  - Visual horizontal bar showing the percentage of the current day elapsed.
  - Live percentage readout (`Today Progress: XX.XX%`).
- **Flicker-Free Rendering**
  - Uses `turtle.tracer(0)` + `turtle.update()` for smooth, flicker-free redraws.
- **Zero External Dependencies**
  - Uses only Python built-in libraries: `turtle`, `math`, `time`, `datetime`.

---

## 🎨 Visual Theme

| Element | Color |
| :--- | :--- |
| Background | `#121212` (Dark Charcoal) |
| Clock Rim & Progress Bar | `#00E5FF` (Cyan) |
| Hour Hand | `#FFFFFF` (White) |
| Minute Hand & Digital Time | `#00FF88` (Neon Green) |
| Second Hand | `#FF2E63` (Pink/Red) |
| Minor Ticks | `#666666` (Muted Grey) |
| Numerals & Date Text | `#FFFFFF` (White) |

---

## 📋 Requirements

- **Python 3.7 or newer**
- **Tkinter / Tcl-Tk** (bundled with standard Python installers on Windows and macOS; on Linux install `python3-tk`)

No third-party packages are required.

---

## 🚀 Getting Started

### 1. Save the script
Save the main script as `timer.py`.

### 2. Run the program
Open a terminal in the project folder and run:

```bash
python timer.py
```

Or on systems with both Python 2 and 3:

```bash
python3 timer.py
```

### 3. Stop the program
- Close the turtle graphics window, **or**
- Press `Ctrl + C` in the terminal / IDE console.

---

## 🗂️ Project Structure

```text
.
├── timer.py      # Main application script
└── README.md     # Project documentation and license
```

---

## 🔍 Code Overview

| Function | Description |
| :--- | :--- |
| `init_screen()` | Sets up the `900x760` window, dark background, title, and disables auto-tracing. |
| `draw_circle(radius, color, width)` | Draws the outer clock rim circle. |
| `draw_ticks(radius)` | Draws 60 minute/second tick marks around the clock face. |
| `draw_numbers(radius)` | Places hour numerals 1–12 inside the dial. |
| `draw_hand(length, angle_deg, width, color)` | Draws a clock hand at a given clockwise angle from 12 o'clock. |
| `draw_datetime_text(now)` | Renders the date, weekday, and `HH:MM:SS` time below the clock. |
| `draw_progress_bar(seconds_passed)` | Draws the 24-hour progress bar and percentage text. |
| `main()` | Runs the real-time redraw loop every `0.05` seconds and handles clean exit. |

---

## 🛠️ Customization

- **Window size:** Change `turtle.setup(900, 760)` in `init_screen()`.
- **Refresh rate:** Adjust `time.sleep(0.05)` in `main()` (smaller value = smoother animation, higher CPU usage).
- **Stepped vs. sweeping second hand:** Replace `second` with `int(second)` when calculating `sec_angle` in `main()`.
- **Clock size:** Change the `220` radius passed to `draw_circle`, `draw_ticks`, and `draw_numbers`.
- **Colors:** Edit the hex color strings in the `draw_*` functions.
- **Language:** Update `weekdays` in `draw_datetime_text()` and labels in `draw_progress_bar()` as needed.

---

## 🩺 Troubleshooting

| Problem | Solution |
| :--- | :--- |
| `ModuleNotFoundError: No module named '_tkinter'` | Reinstall Python from [python.org](https://www.python.org/) with **"tcl/tk and IDLE"** enabled, or install `python3-tk` on Linux (`sudo apt install python3-tk`). |
| `_tkinter.TclError: no display name` | Run in a desktop GUI environment rather than a headless terminal/WSL without display support. |
| Window opens behind the IDE | Use `Alt + Tab` to focus the window titled **Analog Clock & Day Progress - Turtle**. |
| PyCharm runs another file | Right-click inside `timer.py` and select **Run 'timer'**. |

---

## 🤝 Contribution & Support

- **Contributions:** Pull requests, suggestions, and improvements are welcome.
- **License Compatibility:** By contributing to this project, you agree that your contributions will be licensed under the MIT License.
- **Contact:** Replace Li An Ming with your name/handle before publishing.

---

## ⚖️ License

MIT License

Copyright (c) 2026 Li An Ming 

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
