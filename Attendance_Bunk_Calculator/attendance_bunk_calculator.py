total_classes = int(input("Total classes held: "))
classes_attended = int(input("Classes attended: "))
attendance_threshold = int(input("Attendance threshold: "))


if total_classes <= 0:
    print("Invalid input. Total classes must be greater than 0.")
elif classes_attended < 0 or classes_attended > total_classes:
    print("Invalid input. Classes attended must be between 0 and total classes.")
elif attendance_threshold <= 0 or attendance_threshold > 100:
    print("Invalid input. Attendance threshold must be between 1 and 100.")    
else:
    current_attendance = (classes_attended/total_classes) * 100
    print(f"Current attendance: {current_attendance:.2f}%")
    if current_attendance >= attendance_threshold:
        safe_bunks = (classes_attended * 100) // attendance_threshold - total_classes
        print(f"You can bunk {safe_bunks} more classes and stay at or above {attendance_threshold}%.")
    elif attendance_threshold == 100:
        print("Cannot reach 100%, already missed classes.")
    else:
        numerator   = attendance_threshold * total_classes - 100 * classes_attended
        denominator = 100 - attendance_threshold
        classes_needed = (numerator + denominator - 1) // denominator
        print(f"You need to attend {classes_needed} more classes in a row to reach {attendance_threshold}%.")
