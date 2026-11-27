# Automated Password Generator

A Python tool that generates random passwords and saves them to a dated
Excel spreadsheet. Supports optional CLI arguments for password length,
label, and execution mode.

---

## Features

- **Random password generation** — letters, digits, and punctuation
- **Excel export** — saves each generated password to an `.xlsx` file using `openpyxl`
- **Logging** — all events written to `app.log` with timestamps
- **CLI arguments** — customize length, label, and execution mode
- **Modular structure** — generator, Excel writer, and logger are separate modules

---

## Requirements

```bash
pip install openpyxl