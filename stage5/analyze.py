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
