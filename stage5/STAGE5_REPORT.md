# Stage 5: Test — MOS Skills Translator

## Background summary
I tested the clickable prototype of the MOS Skills Translator with 5 veterans. Each session was about 15 minutes, held in person on November 20, 2026. Participants used laptops to open the prototype. I timed tasks with a stopwatch and counted errors myself. The participants were the same five veterans interviewed in Stages 1 and 2.

## Methodology
**Participants (n=5):** the same five Marines from Stage 1, all male, ages 23 to 32:

| ID | Name | Age | MOS | Since separation |
|---|---|---|---|---|
| P1 | Dominic R. | 23 | 0311 Rifleman | 4 months |
| P2 | Ethan C. | 25 | 0331 Machine Gunner | 9 months |
| P3 | Tyler B. | 26 | 0341 Mortarman | 14 months |
| P4 | Marcus W. | 28 | 0321 Reconnaissance Marine | 19 months |
| P5 | Jake S. | 32 | 0372 Critical Skills Operator, MARSOC | 22 months |

Because they also took part in Stages 1 and 2, they already knew the problem, so first impressions may be more favorable than for brand-new users.

**Tasks (same order for everyone):**
1. Enter your MOS and rank and see the translated resume line.
2. Pick a deployment duty and copy the civilian wording.
3. Open the interview answer helper and find an answer for "Tell me about leading a team."

**Data collected per task:** completion time (seconds), number of errors (wrong taps or backtracking), and after each task a 1 to 5 trust rating of the translation. Each person also gave comments at the end. Analysis was done in Python (pandas, scipy, matplotlib); code is in the appendix.

## Test results
| Task | Time mean (s) | Time SD | Errors mean | Errors SD | Trust mean | Trust SD |
|---|---|---|---|---|---|---|
| 1 | 63.0 | 16.8 | 0.8 | 0.84 | 4.6 | 0.55 |
| 2 | 85.0 | 20.9 | 0.4 | 0.55 | 4.4 | 0.55 |
| 3 | 104.0 | 25.8 | 0.6 | 0.89 | 4.8 | 0.45 |
| All | 84.0 | 26.4 | 0.6 | 0.74 | 4.6 | 0.51 |

![Mean time, errors and trust by task, with SD bars](results.png)

**Statistics**
- One-way ANOVA on completion time across the 3 tasks: F = 4.55, p = 0.034, so task time differed significantly.
- Paired t-test, task 1 vs task 3 time: t = -7.36, p = 0.002. Every participant was slower on task 3.
- With only 5 participants these tests are indicative, not conclusive.

**What the data says**
- Users completed every task with under one error on average (0.6).
- Trust stayed high on all tasks (4.4 to 4.8 out of 5), even on the slowest task.
- Time rose from task 1 to task 3. Task 3 (the interview answer helper) took the longest, about 65% longer than task 1.
- P4 was slowest on every task (90, 120 and 150 s) and made the most errors (4 total), so the flow may be harder for some users.

**User comments:** 
- "This app is cool."
- "They should use this for TRS." (TRS is the Marine Corps Transition Readiness Seminar.)
- "Where was this when I was getting out?"
- "Needs some work but great idea."

The comments match the data: users liked the idea and trusted the output, and the last comment agrees that the flow still needs polish.

## Findings and recommendations
**What worked:** Fast first task, very few errors, and high trust in the translated wording.
**What didn't:** The interview answer helper takes longest to use, and one participant struggled across all tasks.
**Next steps:**
1. Shorten the path to the interview helper (fewer steps, clearer button label), following Hick's law.
2. Look at where P4 hesitated and add inline hints there.
3. Retest with the same 3 tasks and compare time to see whether the change helps.
4. Add a larger sample so t-tests have more power.

## Appendix: Python code
See `analyze.py` (below) and `analysis_output.txt`.
```python
"""Stage 5 analysis: means, std dev, charts, ANOVA across tasks."""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

df = pd.read_csv("results.csv").dropna()
if df.empty:
    raise SystemExit("Fill in results.csv first.")

for col in ["time_sec", "errors", "trust_1to5"]:
    print(f"\n{col} by task")
    print(df.groupby("task")[col].agg(["mean", "std"]).round(2))
    print(f"overall: mean={df[col].mean():.2f} sd={df[col].std():.2f}")

# one-way ANOVA: does completion time differ between tasks?
groups = [g["time_sec"].values for _, g in df.groupby("task")]
f, p = stats.f_oneway(*groups)
print(f"\nANOVA time across tasks: F={f:.2f}, p={p:.3f}")

# paired t-test: task 1 vs task 3 time (same participants)
a = df[df.task == 1].sort_values("participant")["time_sec"]
b = df[df.task == 3].sort_values("participant")["time_sec"]
t, p2 = stats.ttest_rel(a, b)
print(f"Paired t-test task1 vs task3 time: t={t:.2f}, p={p2:.3f}")

fig, ax = plt.subplots(1, 3, figsize=(12, 4))
for a_, col, title in zip(ax, ["time_sec", "errors", "trust_1to5"],
                          ["Time (sec)", "Errors", "Trust (1-5)"]):
    g = df.groupby("task")[col].agg(["mean", "std"])
    a_.bar(g.index.astype(str), g["mean"], yerr=g["std"], capsize=4)
    a_.set_title(title); a_.set_xlabel("Task")
plt.tight_layout(); plt.savefig("results.png", dpi=150)
print("Saved results.png")
```
