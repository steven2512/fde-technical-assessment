# I. Questions to ask the owner to make business's requirement clear:

1. Do you want the 6 booking / tutor / day rule to be strictly enforced or just a warning?

    - If strictly enforced, I would block a booking that pushes a tutor above 6 lessons.
    - If it is only a warning, I would still allow the booking but show the problem to the receptionist.

2. Do you want a single session to never have 2 students at once or just a warning?

    - If never allowed, shared sessions would be treated as conflicts.
    - If they are allowed, I would need to distinguish shared sessions from accidental overlaps.

    - Bonus question:
        - if shared classroom is allowed, up to how many students are allowed in the same room?

# II. Anything in the brief that does not hold together:

1. Lessons are meant to be one-to-one but receptionists put 2 students at once on purpose.

2. No tutors should have more than 6 bookings a day, but Mai broke that rule, but owner wants it enforced

3. The lesson is said to be "final" at 16:00 today for tomorrow's schedule, however, changes can still happen after that. So "final" is looser than expected.

# III. Assumptions I made

1. Cancelled lessons no longer occupy the student, tutor or room slot.

2. A no-show still counts as a booked lesson because the tutor and room were still reserved for that time.

3. Back-to-back lessons are not considered overlapping. For example, one lesson ending at 10:00 and another starting at 10:00 is valid.

4. For this prototype, conflicts are reported but not automatically fixed.

5. This conflict detection feature does not depend on the current date, so I do not use the real system clock or a pinned "today" value.

# IV. This tool likely needs:

1. Conflict dection system
   - Detect overlapping student/tutor/room bookings

2. Tutor's schedule view
   - Show tutors who they teach, when, and what room for the day

3. Cancellation Handling:
   - Automatically mark cancellation, apply late-fee if needed, and reopen the slot.

4. Mark the changes separately:
   - if a change happens after 16:00, store them separately and don't override original

5. Enforce the 1 student per session
   - debatable, depends on the owner

6. Enforce the max 6 bookings / tutor / day
   - debatable, depends on the owner

7. Suggest the next family to move up to the empty spot

# V. What feature do I choose?

1. Chosen feature:
   - Conflict dection system
     - Detect overlapping student/tutor/room bookings

2. Why?
   - This is the feature that does not conflict between the owner, receptionist, or the tutors and is the most devastating financially for the business / owner if left unattended.

   - For example, if 2 rooms at 3 PM are taken up by the same student via a booking mistake, that student can physically only be in one, however since that student booked that slot of the other room, that room is left empty, and lose money for the owner, which could have been utilized by another class.

   - It also confuses other customers if they see the schedule.

   - I would leave the others broken, not because they are not worth fixing, but they have a lower priority. Here are the reasons:

     - Tutor's schedule view:
       - This only improves visibility, but does not prevent bad data from the root

     - Cancellation handling:
       - Cancellations are still manageable manually, and overall accounts for a small number of cases.

     - Mark post-16:00 changes separately
       - This improves the auditing aspects, but it still isn't as crucial as the impossible conflicts resolving.

     - 1 student per session
       - Mai mentioned the families like it, so it's unclear whether owner would say after taking that into consideration

     - 6 bookings / tutor / day:
       - Owner wants it enforced, but Mai breaks the rule, so it needs further clarification. Also, in finacial terms, it doesn't really hurt the business too much because a slot booked is money made, no matter which tutor is assigned on it.

     - Suggest next family to move up:
       - It improves utilization but an optimization rather a huge ROI action.

# VI: Design and feature build

## Data Model:

### lessons_export.csv
- lesson_id
- date
- start_time
- duration_min
- student
- tutor_id
- room
- status

### tutors.csv
- tutor_id
- tutor_name

## How do I reprent a booking cancelled or moved after tutor was told?

- I would not delete the original booking information.

- For a cancelled booking, I would keep the lesson and record its status as cancelled.

- For a moved booking, I would keep a separate change record containing the original booking, the new details, and when the change happened.

- This improves the auditability of our records and makes it possible to know what the tutor was originally told.

## Which rule do I enforce in the database and in code

### In a production database:

- lesson_id: should be unique
- tutor_id: lesson should reference an existent tutor_id
- status: should only hold values that are predefined

-> reason: these are basic data integrity rules that should be difficult to break.

- This prototype does not use a database. The supplied CSV files are treated as read-only seed data.

### In Code:

- Same student cannot have overlapped booking
- same tutor cannot have overlapped booking
- same room cannot have overlapped booking

-> reason: more nuances and more comparisons between multiple lessons

## API shape

This conflict detection feature exposes this endpoint:

`GET /conflicts`

This returns all conflicts found in the lesson data, including the conflict type and the lessons involved.

### Student overlap

```json
{
  "type": "student_overlap",
  "student": "Nguyen Van A",
  "lesson_ids": ["L10", "L14"]
}
```

### Tutor overlap

```json
{
  "type": "tutor_overlap",
  "tutor_id": "T03",
  "lesson_ids": ["L08", "L11"]
}
```

### Room overlap

```json
{
  "type": "room_overlap",
  "room": "Room 2",
  "lesson_ids": ["L05", "L09"]
}
```

## Alternative but rejected endpoint

I did consider `POST /conflicts/fix`

This basically does the moving and also reassigning the lessons

However, this feature is invasive and could potentially create new conflicts, or unapproved behaviours (by the onwer).

For a quick prototype and also a safer version, this sytem only detects and reports conflicts.

# VII. If I had another week

1. I would add proper booking and change history storage so changes after 16:00 can be tracked without overwriting what the tutor was originally told.

2. I would add a daily tutor schedule view so tutors and receptionists have one clear source of truth.

3. Once the owner clarifies the shared-session and 6-booking rules, I would either enforce them or show warnings depending on the decision.

# VIII. What I know is weak

1. The prototype reads directly from CSV files and does not have persistent database storage.

2. Conflict detection compares lessons against each other in application code. This is simple and fine for the small seed dataset, but would need to be improved if the number of bookings became much larger.

3. The system reports conflicts but does not provide a workflow for staff to resolve them.

# IX. Where AI assisted

- I used an AI assistant to help me break down the assessment requirements, discuss possible feature priorities, and explain unfamiliar Python and FastAPI concepts.

- It also assisted with the initial structure of the conflict detection code.

- I reviewed the implementation while building it and kept the final version small enough that I can explain the logic myself.

# X. One idea I rejected

- I rejected automatically fixing conflicts with something like `POST /conflicts/fix`.

- Automatically moving a lesson or changing its tutor or room could make decisions the owner has not approved and could create another conflict somewhere else.

- I decided reporting the problem clearly is safer for this prototype.