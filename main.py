# Prompt the user for their score, remove any trailing "%" sign, and convert to float so decimals work
score = float(input("What was your score?: ").rstrip("%"))

# Validate input first so out-of-range values (< 0 or > 100) do not get graded as real scores
if score < 0 or score > 100:
  print("Invalid score, please enter a valid score between 0 and 100.")
else:
  # Arithmetic calculation stored in a well-named variable (e.g., points remaining to reach 100)
  points_to_full = 100 - score

  # Chained conditional; stops at the first True threshold
  if score >= 90:
    print("Grade:A*")

  elif score >= 80:
    print("Grade:A")

  elif score >= 70:
    print("Grade:B")

  elif score >= 60:
    print("Grade:C")

  elif score >= 50:
    print("Grade:D")

  elif score >= 40:
    print("Grade:E")

  else:
    print("Grade:F")

  # Second separate decision: check pass/retake status using < 50% as the cutoff
  if score < 50:
    print("You need to retake this quiz!")
    
  else:
    print("You passed! ")
