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
├── personal_note.txt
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

## What I saw

Running `GET /conflicts` against the supplied seed data returned 4 conflict records:

- `L007` and `L008`
  - student overlap for Le Minh Chau

- `L009` and `L010`
  - tutor overlap for T1
  - room overlap for R1

- `L033` and `L034`
  - tutor overlap for T1

The `L009` and `L010` pair matches the shared-session behaviour mentioned in the brief. The prototype reports this rather than automatically deciding whether the shared session should be allowed.

Example response:

```json
{
  "count": 4,
  "conflicts": [
    {
      "type": "student_overlap",
      "student": "Le Minh Chau",
      "lesson_ids": ["L007", "L008"]
    },
    {
      "type": "tutor_overlap",
      "tutor_id": "T1",
      "lesson_ids": ["L009", "L010"]
    },
    {
      "type": "room_overlap",
      "room": "R1",
      "lesson_ids": ["L009", "L010"]
    },
    {
      "type": "tutor_overlap",
      "tutor_id": "T1",
      "lesson_ids": ["L033", "L034"]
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

The supplied export is already structurally valid, so the prototype focuses on detecting business-rule conflicts rather than cleaning the data.

## Date handling

The conflict detector compares the dates contained directly in the supplied lesson export.

It does not depend on the real current date or system clock, so a runtime "today" value is not required for this feature.

## Notes

The tool only detects and reports conflicts.

It does not automatically move, cancel, or reassign lessons because those actions depend on business rules that still need clarification.

The prototype also does not use a database. Database constraints described in `DECISIONS.md` describe how I would protect basic data integrity in a production version.