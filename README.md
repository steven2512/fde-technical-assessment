# Bright Path Conflict Detection

A small API that detects scheduling conflicts in the supplied tutoring lesson data.

The tool checks for:

- student overlaps
- tutor overlaps
- room overlaps

Cancelled lessons are ignored because they no longer occupy a scheduling slot.

## Project structure

```text
fde-technical-assessment/
│
├── data/
│   ├── lessons_export.csv
│   └── tutors.csv
│
├── src/
│   ├── main.py
│   └── conflict_detector.py
│
├── docs/
│   └── 01-tutoring-scheduling.pdf
│
├── DECISIONS.md
├── README.md
├── README.txt
└── requirements.txt
```

## Install

From the project root:

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn src.main:app --reload
```

The API will run at:

`http://127.0.0.1:8000`

## Conflict endpoint

Open:

`http://127.0.0.1:8000/conflicts`

Or use FastAPI's built-in API page:

`http://127.0.0.1:8000/docs`

The endpoint returns the number of conflicts and the lessons involved.

Example:

```json
{
  "count": 1,
  "conflicts": [
    {
      "type": "student_overlap",
      "student": "Le Minh Chau",
      "lesson_ids": ["L007", "L008"]
    }
  ]
}
```

## Conflict types

- `student_overlap` - the same student has overlapping lessons
- `tutor_overlap` - the same tutor has overlapping lessons
- `room_overlap` - the same room has overlapping lessons

## Seed data

The supplied CSV files are used as seed data.

The original CSV files are not modified by the application.

## Notes

The tool only detects and reports conflicts.

It does not automatically move, cancel, or reassign lessons because those actions depend on business rules that still need clarification.