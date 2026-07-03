"""
Test Cases Runner
=================
Runs all required test cases automatically and prints results.
Uses the CollegeAssistant directly (no interactive input).
"""

from agent.assistant import CollegeAssistant
from utils.ui import print_banner, print_divider


TEST_CASES = [
    {
        "id": 1,
        "description": "Attendance Eligibility Check",
        "query": "I attended 72 classes out of 90. Am I eligible for exams?",
    },
    {
        "id": 2,
        "description": "Result & Grade Calculation",
        "query": "My marks are 95, 90, 88, 91 and 87. What is my grade?",
    },
    {
        "id": 3,
        "description": "Fee Balance Check",
        "query": "My course fee is 50000 and I have paid 35000. How much fee is pending?",
    },
    {
        "id": 4,
        "description": "Library Fine Calculation",
        "query": "I returned a library book 8 days late. What is the fine amount?",
    },
    {
        "id": 5,
        "description": "Hostel Fee Calculation",
        "query": "Hostel fee is 6000 per month and I stayed for 5 months. Calculate my hostel fee.",
    },
    {
        "id": 6,
        "description": "Student Information Lookup (Bonus)",
        "query": "Show student information for Student ID 101.",
    },
    {
        "id": 7,
        "description": "Multi-Tool Challenge",
        "query": (
            "I attended 80 classes out of 100. "
            "My marks are 90, 85, 88, 92 and 95. "
            "My course fee is 60000 and I paid 45000. "
            "Please give me attendance status, grade, and pending fee."
        ),
    },
]


def run_tests():
    print_banner()
    print("  🧪 Running All Test Cases...\n")

    assistant = CollegeAssistant()

    for tc in TEST_CASES:
        print_divider("═")
        print(f"  Test Case {tc['id']}: {tc['description']}")
        print_divider()
        print(f"  📥 Query: {tc['query']}")
        print_divider()

        response = assistant.chat(tc["query"])
        print(f"\n  📤 Response:\n{response}\n")

    print_divider("═")
    print("  ✅ All test cases completed!\n")


if __name__ == "__main__":
    run_tests()
