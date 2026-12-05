# Grade Checker Plan (Pseudocode)

1. START
2. Prompt user for `score` as text; strip trailing "%" and convert to float (`score`).
3. IF `score < 0` OR `score > 100`:
     PRINT "Invalid score, please enter a valid score between 0 and 100."
   ELSE:
     CALCULATE `points_to_full = 100 - score`
     IF `score >= 90`:
       PRINT "Grade:A*"
     ELSE IF `score >= 80`:
       PRINT "Grade:A"
     ELSE IF `score >= 70`:
       PRINT "Grade:B"
     ELSE IF `score >= 60`:
       PRINT "Grade:C"
     ELSE IF `score >= 50`:
       PRINT "Grade:D"
     ELSE IF `score >= 40`:
       PRINT "Grade:E"
     ELSE:
       PRINT "Grade:F"

     IF `score < 50`:
       PRINT "You need to retake this quiz!"
     ELSE:
       PRINT "You passed! "
4. END
