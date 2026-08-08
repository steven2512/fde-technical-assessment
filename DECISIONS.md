# I. Questions to ask the owner to make business's requirement clear:

1. Do you want the 6 booking / tutor / day rule to be strictly enforced or just a warning?

2. Do you want a single session to never have 2 students at once or just a warning?

    - Bonus question:
        - if shared classroom is allowed, up to how many students are allowed in the same room?

# II. Anything in the brief that does not hold together:

1. Lessons are meant to be one-to-one but receptionists put 2 students at once on purpose.

2. No tutors should have more than 6 bookings a day, but Mai broke that rule, but owner wants it enforced

3. The lesson is said to be "final" at 16:00 today for tomorrow's schedule, however, changes can still happen after that. So "final" is looser than expected.

# III. This tool likely needs:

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

# IV. What feature do I choose?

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


# V: Design and feature build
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

## How do I reprent a booking cancelled after tutor was told?

- I would keep a separate change record containing the original booking, the new details, and when the change happened

- This improves the auditability of our records for future optimization.

## Which rule do I enforce in the database and in code

### In database:
- lesson_id: should be unique
- tutor_id: lesson should reference an existent tutor_id
- status: should only hold values that are predefined

-> reason: basic data integrity rules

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

