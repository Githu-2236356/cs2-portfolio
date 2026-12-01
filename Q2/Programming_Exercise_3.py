# nate signature unnecessary comment
import time

try:
  print("Science Club Supply Organizer")
  print()
  supplies = ["Glue", "Scissors", "Paper"]
  time.sleep(0.4)
  print("Original Supplies:")
  time.sleep(0.4)
  print(supplies)
  supplies.append("Tape")
  time.sleep(0.4)
  print("After Adding Tape:")
  time.sleep(0.4)
  print(supplies)
  time.sleep(0.4)
  supplies.insert(1, "Markers")
  print("After Inserting Markers:")
  time.sleep(0.4)
  print(supplies)
  time.sleep(0.4)
  supplies.remove("Glue")
  print("After Removing Glue:")
  time.sleep(0.4)
  print(supplies)
  time.sleep(0.4)
  print("Total Supplies:", len(supplies))
  time.sleep(0.4)
  print()
  print("Classroom Attendance Counter")
  time.sleep(0.4)
  attendance = [
    "Present", "Absent", "Present",
    "Present", "Absent", "Present"
  ]
  for i in range(len(attendance)):
      time.sleep(0.4)
      print(f"Student {i + 1}: {attendance[i]}")
  time.sleep(0.4)
  present_count = attendance.count("Present")
  absent_count = attendance.count("Absent")
  total_students = len(attendance)
  time.sleep(0.4)
  print("\nAttendance Summary")
  time.sleep(0.4)
  print("Total Students:", total_students)
  time.sleep(0.4)
  print("Present:", present_count)
  time.sleep(0.4)
  print("Absent:", absent_count)
  
except ValueError:
  print("Something went wrong")
