def attendance(name,percentage):
  name = input("Enter employee name:")
  working_days = int(input("Ennter no. of working days:"))
  attended = int(input("Enter Attended days:"))
  percentage =(working_days/attended)*100
  if percentage >= 75:
    return 'Eligible'
  else:
    return 'Not eligible'
  print("Name:",name)
  print("Employee attended days:",attended)
  print("Eligiblity:",percentage)
