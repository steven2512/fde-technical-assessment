from fastapi import FastAPI
from src.conflict_detector import load_lessons, find_conflicts


# Create the FastAPI application
app = FastAPI()

# Load the lesson data once when the server starts
lessons = load_lessons()


@app.get("/conflicts")
def get_conflicts():
    # Run the conflict detection logic on the loaded lessons
    conflicts = find_conflicts(lessons)

    # Return a simple JSON response with the total
    # number of conflicts and the conflict details
    return {
        "count": len(conflicts),
        "conflicts": conflicts
    }