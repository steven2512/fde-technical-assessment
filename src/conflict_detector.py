import pandas as pd


def load_lessons():
    # Load the supplied lesson CSV into a pandas DataFrame
    lessons = pd.read_csv("data/lessons_export.csv")

    # Combine the separate date and start_time columns
    # so we can compare full lesson times more easily
    lessons["start"] = pd.to_datetime(
        lessons["date"] + " " + lessons["start_time"]
    )

    # Work out the end time using the lesson duration
    lessons["end"] = lessons["start"] + pd.to_timedelta(
        lessons["duration_min"],
        unit="m"
    )

    # Cancelled lessons should not take up a student,
    # tutor, or room slot anymore
    return lessons[lessons["status"] != "cancelled"].copy()


def find_conflicts(lessons):
    conflicts = []

    # Compare each lesson with every lesson that comes after it
    # so we do not compare the same pair twice
    for i in range(len(lessons)):
        for j in range(i + 1, len(lessons)):
            first = lessons.iloc[i]
            second = lessons.iloc[j]

            # Lessons on different days cannot overlap
            if first["date"] != second["date"]:
                continue

            # Two lessons overlap when each one starts
            # before the other one has finished
            overlaps = (
                first["start"] < second["end"]
                and second["start"] < first["end"]
            )

            # If the times do not overlap, there is no conflict
            if not overlaps:
                continue

            # Keep the lesson IDs so the result shows
            # exactly which bookings caused the conflict
            lesson_ids = [
                first["lesson_id"],
                second["lesson_id"]
            ]

            # Check whether the same student is double-booked
            if first["student"] == second["student"]:
                conflicts.append({
                    "type": "student_overlap",
                    "student": first["student"],
                    "lesson_ids": lesson_ids
                })

            # Check whether the same tutor is double-booked
            if first["tutor_id"] == second["tutor_id"]:
                conflicts.append({
                    "type": "tutor_overlap",
                    "tutor_id": first["tutor_id"],
                    "lesson_ids": lesson_ids
                })

            # Check whether the same room is used at the same time
            if first["room"] == second["room"]:
                conflicts.append({
                    "type": "room_overlap",
                    "room": first["room"],
                    "lesson_ids": lesson_ids
                })

    return conflicts