# Bright Path Conflict Detection

A small API that checks the supplied lesson export for overlapping student, tutor and room bookings.

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

Then open:

`http://127.0.0.1:8000/conflicts`

## Conflict types

- `student_overlap`
- `tutor_overlap`
- `room_overlap`

Cancelled lessons are ignored because they no longer occupy a scheduling slot.

The original CSV files are treated as seed data and are not modified.