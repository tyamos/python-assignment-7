"""
Attendance Register

Task:
- Track attendance of students.
- Use a dictionary { "student_id": {"name": str, "present_days": list, "absent_days": list} }
- Functions to mark attendance, check history, and get reports.
- Use your head/logic to mark multiple students at once.
- Use **kwargs for flexible reporting (e.g., only_present=True).

// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Student class with mark_present() and mark_absent().
- AttendanceRegister class that manages records.
"""

import datetime

attendance = {}

def register_student(student_id, name):
    """Register a student in the system."""
    attendance[student_id] = {
        "name": name,
        "present_days": [],
        "absent_days": []
    }

def mark_present(student_ids):
    """Mark multiple students as present for today."""
    today = str(datetime.date.today())
    for student_id in student_ids:
        if student_id in attendance:
            if today not in attendance[student_id]["present_days"]:
                attendance[student_id]["present_days"].append(today)

def mark_absent(student_ids):
    """Mark multiple students as absent for today."""
    today = str(datetime.date.today())
    for student_id in student_ids:
        if student_id in attendance:
            if today not in attendance[student_id]["absent_days"]:
                attendance[student_id]["absent_days"].append(today)

def get_report(**kwargs):
    """
    Generate attendance report with optional filters.
    Filters: only_present=True, only_absent=True
    """
    report = {}
    only_present = kwargs.get("only_present", False)
    only_absent = kwargs.get("only_absent", False)

    for student_id, record in attendance.items():
        if only_present and not record["present_days"]:
            continue
        if only_absent and not record["absent_days"]:
            continue
        report[student_id] = record

    return report

# Example Usage
register_student("S1", "Bethel")
register_student("S2", "Dre")
register_student("S3", "Bob")

mark_present(["S1", "S3"])
mark_absent(["S2"])

print("Full Report:", get_report())
print("Only Present:", get_report(only_present=True))
print("Only Absent:", get_report(only_absent=True))

