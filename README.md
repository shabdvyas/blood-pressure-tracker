# Blood Pressure Tracker

![Python](https://img.shields.io/badge/python-3.8%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Stdlib](https://img.shields.io/badge/stdlib-only-orange)

Log blood pressure readings and spot trends over time, with AHA/ACC categories for each reading.

## Features

- Log systolic/diastolic readings with optional pulse and date, stored in a JSON log
- `--list` shows every reading; `--stats` shows averages, highest/lowest, and the latest reading
- Each reading is categorised: Normal, Elevated, Stage 1, Stage 2, or Hypertensive crisis (AHA/ACC)
- Validates readings (e.g. diastolic must be lower than systolic) and supports a custom `--data` file

> This is a personal log, not medical advice. See a doctor for diagnosis or treatment.

## How to Run

```bash
python3 blood_pressure_tracker.py --add 118 76 --pulse 68
python3 blood_pressure_tracker.py --list
python3 blood_pressure_tracker.py --stats
python3 blood_pressure_tracker.py --stats --data my_bp.json
```

## Example Output

```
$ python3 blood_pressure_tracker.py --add 118 76 --pulse 68
Logged 118/76 (pulse 68) on 2026-12-07 - Normal

$ python3 blood_pressure_tracker.py --stats
Readings logged: 1
Latest: 118/76 on 2026-12-07 - Normal
Average: 118/76 - Normal
Highest: 118/76   Lowest: 118/76
Average pulse: 68 bpm
```

## Author

Shabd Vyas
