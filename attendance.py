from datetime import datetime


def calculate_attendance(entry_time: int, exit_time: int) -> str:
    """
    Determines employee attendance status based on entry and exit time.
    Time format: 24-hour integer (0–24)
    """

    # Validation
    if entry_time < 0 or entry_time > 24 or exit_time < 0 or exit_time > 24:
        return "Invalid"

    if exit_time < entry_time:
        return "Invalid"

    # Full Day
    if entry_time <= 8 and exit_time >= 18:
        return "Full Day"

    # Overtime
    if entry_time <= 8 and exit_time > 18:
        return "Overtime"

    # Short Day
    if (entry_time <= 8 and exit_time < 13) or (8 < entry_time < 13 and 13 <= exit_time <= 18):
        return "Short Day"

    # Half Day
    if (entry_time <= 8 and 13 <= exit_time < 18) or (8 < entry_time < 13 and exit_time >= 18):
        return "Half Day"

    # Absent
    if entry_time > 8 or exit_time < 13:
        return "Absent"

    return "Invalid"


print("=" * 50)
print("EMPLOYEE ATTENDANCE MANAGEMENT SYSTEM")
print("=" * 50)

print("Date:", datetime.now().strftime("%d %b %Y"))

employees = int(input("\nEnter number of employees: "))

summary = {
    "Overtime": 0,
    "Full Day": 0,
    "Half Day": 0,
    "Short Day": 0,
    "Absent": 0,
    "Invalid": 0,
}

for i in range(1, employees + 1):
    print(f"\nEmployee {i}")

    entry_time = int(input("Enter entry time (0–24): "))
    exit_time = int(input("Enter exit time (0–24): "))

    status = calculate_attendance(entry_time, exit_time)
    print("Status:", status)

    if status in summary:
        summary[status] += 1


print("\n" + "=" * 50)
print("ATTENDANCE SUMMARY")
print("=" * 50)

print(f"{'Status':<15}{'Count'}")
print("-" * 25)

for status, count in summary.items():
    print(f"{status:<15}{count}")