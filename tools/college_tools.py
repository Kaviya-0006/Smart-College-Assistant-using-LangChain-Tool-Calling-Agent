"""
College Assistant Tools
=======================
Six tools decorated with @tool for LangChain Tool Calling Agent.
Each tool is self-contained with clear docstrings that guide the LLM
on when and how to invoke it.
"""

from langchain_core.tools import tool
from datetime import date


# ─── 1. Attendance Calculator ─────────────────────────────────────────────────

@tool
def attendance_calculator(total_classes: int, attended_classes: int) -> str:
    """
    Calculate a student's attendance percentage and exam eligibility.

    Use this tool when the student mentions:
    - How many classes they attended out of total classes
    - Whether they are eligible for exams
    - Their attendance percentage

    Args:
        total_classes: Total number of classes conducted.
        attended_classes: Number of classes the student attended.

    Returns:
        Attendance percentage and exam eligibility status.
    """
    if total_classes <= 0:
        return "❌ Error: Total classes must be greater than zero."
    if attended_classes < 0 or attended_classes > total_classes:
        return "❌ Error: Attended classes must be between 0 and total classes."

    percentage = (attended_classes / total_classes) * 100
    eligible = percentage >= 75
    status = "✅ Eligible for Exam" if eligible else "❌ Not Eligible for Exam"

    return (
        f"📊 Attendance Report\n"
        f"{'─'*30}\n"
        f"  Total Classes    : {total_classes}\n"
        f"  Attended Classes : {attended_classes}\n"
        f"  Attendance %     : {percentage:.2f}%\n"
        f"  Exam Eligibility : {status}\n"
        f"{'─'*30}\n"
        f"  {'Minimum required attendance is 75%.'}"
    )


# ─── 2. Result Calculator ─────────────────────────────────────────────────────

@tool
def result_calculator(
    subject1: float,
    subject2: float,
    subject3: float,
    subject4: float,
    subject5: float,
) -> str:
    """
    Calculate a student's average marks, grade, and pass/fail status for 5 subjects.

    Use this tool when the student provides marks for 5 subjects and wants to know:
    - Their average marks
    - Their grade (A / B / C / D)
    - Whether they passed or failed

    Grading:
        Average >= 90 → Grade A
        Average 75–89 → Grade B
        Average 60–74 → Grade C
        Average < 60  → Grade D
        Pass if Average >= 50, otherwise Fail.

    Args:
        subject1: Marks for subject 1 (0–100).
        subject2: Marks for subject 2 (0–100).
        subject3: Marks for subject 3 (0–100).
        subject4: Marks for subject 4 (0–100).
        subject5: Marks for subject 5 (0–100).

    Returns:
        Average marks, grade, and pass/fail status.
    """
    marks = [subject1, subject2, subject3, subject4, subject5]

    # Validate marks
    for i, m in enumerate(marks, 1):
        if not (0 <= m <= 100):
            return f"❌ Error: Marks for subject {i} must be between 0 and 100."

    average = sum(marks) / 5

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"

    result = "✅ PASS" if average >= 50 else "❌ FAIL"

    subject_lines = "\n".join(
        f"  Subject {i}        : {m:.1f}" for i, m in enumerate(marks, 1)
    )

    return (
        f"📝 Result Report\n"
        f"{'─'*30}\n"
        f"{subject_lines}\n"
        f"{'─'*30}\n"
        f"  Average Marks    : {average:.2f}\n"
        f"  Grade            : {grade}\n"
        f"  Result           : {result}\n"
        f"{'─'*30}"
    )


# ─── 3. Fee Balance Calculator ────────────────────────────────────────────────

@tool
def fee_balance_calculator(total_fee: float, amount_paid: float) -> str:
    """
    Calculate the pending (outstanding) course fee for a student.

    Use this tool when the student mentions:
    - Their total course fee and how much they have paid
    - How much fee is still pending or remaining
    - Outstanding fee balance

    Args:
        total_fee: Total course fee amount in rupees (₹).
        amount_paid: Amount already paid by the student in rupees (₹).

    Returns:
        Pending fee amount.
    """
    if total_fee < 0 or amount_paid < 0:
        return "❌ Error: Fee amounts cannot be negative."
    if amount_paid > total_fee:
        return (
            f"💰 Fee Balance Report\n"
            f"{'─'*30}\n"
            f"  Total Fee        : ₹{total_fee:,.2f}\n"
            f"  Amount Paid      : ₹{amount_paid:,.2f}\n"
            f"  Status           : ✅ Overpaid by ₹{amount_paid - total_fee:,.2f}\n"
            f"{'─'*30}"
        )

    pending = total_fee - amount_paid
    status = "✅ Fully Paid" if pending == 0 else f"⚠️  Pending: ₹{pending:,.2f}"

    return (
        f"💰 Fee Balance Report\n"
        f"{'─'*30}\n"
        f"  Total Course Fee : ₹{total_fee:,.2f}\n"
        f"  Amount Paid      : ₹{amount_paid:,.2f}\n"
        f"  Pending Fee      : ₹{pending:,.2f}\n"
        f"  Status           : {status}\n"
        f"{'─'*30}"
    )


# ─── 4. Library Fine Calculator ───────────────────────────────────────────────

@tool
def library_fine_calculator(delayed_days: int) -> str:
    """
    Calculate the library fine for returning a book late.

    Use this tool when the student mentions:
    - Returning a book late / number of days delayed
    - Library fine amount
    - Overdue book fine

    Fine Formula: ₹5 per delayed day.

    Args:
        delayed_days: Number of days the book was returned late.

    Returns:
        Fine amount in rupees.
    """
    if delayed_days < 0:
        return "❌ Error: Delayed days cannot be negative."
    if delayed_days == 0:
        return "✅ No fine. The book was returned on time!"

    fine_per_day = 5
    total_fine = fine_per_day * delayed_days

    return (
        f"📚 Library Fine Report\n"
        f"{'─'*30}\n"
        f"  Delayed Days     : {delayed_days} day(s)\n"
        f"  Fine Per Day     : ₹{fine_per_day}\n"
        f"  Total Fine       : ₹{total_fine}\n"
        f"{'─'*30}\n"
        f"  Please pay your fine at the library counter."
    )


# ─── 5. Hostel Fee Calculator ─────────────────────────────────────────────────

@tool
def hostel_fee_calculator(monthly_fee: float, months_stayed: int) -> str:
    """
    Calculate the total hostel fee for a student based on monthly rate and duration.

    Use this tool when the student mentions:
    - Monthly hostel fee and number of months stayed
    - Total hostel fee calculation
    - Hostel rent / accommodation charges

    Formula: Total Hostel Fee = Monthly Fee × Months Stayed.

    Args:
        monthly_fee: Monthly hostel fee in rupees (₹).
        months_stayed: Number of months the student stayed in the hostel.

    Returns:
        Total hostel fee payable.
    """
    if monthly_fee < 0 or months_stayed < 0:
        return "❌ Error: Fee and months cannot be negative."

    total = monthly_fee * months_stayed

    return (
        f"🏠 Hostel Fee Report\n"
        f"{'─'*30}\n"
        f"  Monthly Fee      : ₹{monthly_fee:,.2f}\n"
        f"  Months Stayed    : {months_stayed} month(s)\n"
        f"  Total Hostel Fee : ₹{total:,.2f}\n"
        f"{'─'*30}"
    )


# ─── 6. Student Information Tool (Bonus) ──────────────────────────────────────

# In-memory student database
STUDENT_DATABASE = {
    "101": {"name": "Rahul",  "department": "CSE", "year": "3rd Year", "cgpa": 8.9},
    "102": {"name": "Priya",  "department": "ECE", "year": "2nd Year", "cgpa": 9.1},
    "103": {"name": "Arjun",  "department": "ME",  "year": "1st Year", "cgpa": 7.8},
    "104": {"name": "Sneha",  "department": "IT",  "year": "4th Year", "cgpa": 9.4},
    "105": {"name": "Vikram", "department": "EEE", "year": "2nd Year", "cgpa": 8.2},
}


@tool
def student_information_tool(student_id: str) -> str:
    """
    Retrieve complete student information from the college database using Student ID.

    Use this tool when the student or user asks to:
    - Look up student details / information
    - Find a student by their ID
    - Check student profile (name, department, year, CGPA)

    Available Student IDs: 101, 102, 103, 104, 105.

    Args:
        student_id: The unique student ID (e.g., "101", "102").

    Returns:
        Complete student information including name, department, year, and CGPA.
    """
    sid = str(student_id).strip()
    student = STUDENT_DATABASE.get(sid)

    if not student:
        available = ", ".join(STUDENT_DATABASE.keys())
        return (
            f"❌ Student ID '{sid}' not found.\n"
            f"   Available IDs: {available}"
        )

    return (
        f"🎓 Student Information\n"
        f"{'─'*30}\n"
        f"  Student ID       : {sid}\n"
        f"  Name             : {student['name']}\n"
        f"  Department       : {student['department']}\n"
        f"  Year             : {student['year']}\n"
        f"  CGPA             : {student['cgpa']}\n"
        f"{'─'*30}"
    )


# ─── Tool List Export ─────────────────────────────────────────────────────────

ALL_TOOLS = [
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator,
    student_information_tool,
]
