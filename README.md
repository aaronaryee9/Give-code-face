# Give-code-face
Aaron Nii Ayitey Aryee

ICIS Cohort D

Grade checker

1. Open main.py in Google Colab or copy its code into a Colab code cell or any Python editor 
2. Run the cell or script python main.py if running from a terminal.
3. When asked with What was your score?, type a score between 0 and 100 (decimals and a trailing % sign, such as 65% or 49.9, are supported) and press enter to view the grade and retake status.

https://grade-glow-pass-check.lovable.app

In Lovable, the 0–100 validation, A*–F grade bands, and < 50 retake rule stayed recognisable, while points_to_full wasn't visibly displayed and was rewritten in JavaScript. Comparing identical test cases across Colab and Lovable exposed mismatches when input fields rejected % or handled decimals differently. Lovable added unrequested card UI, helper labels, and extra styling—nice visually, though unnecessary for the core logic. Students and instructors doing quick quiz checks could use the app, but before sharing it I would display points_to_full, support multi-question scores, and handle blank or non-numeric entries more clearly.

| Test Input | Python (`main.py`) Output | Web App Output |
| :--- | :--- | :--- |
| `92%` | `Grade:A*`<br>`You passed! ` | *(paste Lovable output for `92%`)* |
| `50%` | `Grade:D`<br>`You passed! ` | *(paste Lovable output for `50%`)* |
| `30%` | `Grade:E`<br>`You need to retake this quiz!` | *(paste Lovable output for `30%`)* |
| `0%` | `Grade:F`<br>`You need to retake this quiz!` | *(paste Lovable output for `0%`)* |
| `105%` | `Invalid score, please enter a valid score between 0 and 100.` | *(paste Lovable output for `105%`)* |
