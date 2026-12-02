# Stage 5 Test Script (5 veterans, about 15 min each)

Open `prototype/index.html`. Say aloud: "I'm testing the app, not you."

| Task | Ask the participant to... | Record |
|---|---|---|
| 1 | Enter your MOS and rank and see the translated resume line | time (sec), errors |
| 2 | Pick a deployment duty and copy the civilian wording | time (sec), errors |
| 3 | Open the interview-answer helper and find an answer for "Tell me about leading a team" | time (sec), errors |

After the tasks ask: "How much do you trust this translation? 1 to 5." Then ask what was confusing, what they liked, and what they'd change.
Enter numbers in `results.csv` (one row per participant per task). Run `python analyze.py`.
