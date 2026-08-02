import lightkurve as lk
import matplotlib.pyplot as plt
import os
import time

start_time = time.time()

print("=" * 60)
print("                 PROJECT ASTRA")
print("        Astronomy Research Pipeline v0.6")
print("=" * 60)

print("\nMAIN MENU")
print("1. Analyze Target")
print("2. Exit")

menu = input("\nChoose an option: ")

if menu != "1":
    print("\nGoodbye!")
    quit()

# ----------------------------
# TARGETS
# ----------------------------

targets = {
    1: "RR Lyrae",
    2: "WASP-18",
    3: "TIC 25155310"
}

print("\nAvailable Targets\n")

for number, target in targets.items():
    print(f"{number}. {target}")

while True:

    try:

        choice = int(input("\nSelect Target: "))

        if choice in targets:
            break

        print("Invalid target.")

    except ValueError:
        print("Enter a number.")

selected_target = targets[choice]

folder = os.path.join(
    "Results",
    selected_target.replace(" ", "_")
)

os.makedirs(folder, exist_ok=True)

print("\nConnecting to NASA MAST...")

search = lk.search_lightcurve(
    selected_target,
    mission="TESS"
)

print(search)

print("\nDownloading...")

lc = search.download()

lc = lc.remove_nans()
lc = lc.remove_outliers()

print("Data Ready!")

# ----------------------------
# Statistics
# ----------------------------

points = len(lc)

time_span = lc.time.value.max() - lc.time.value.min()

brightness_min = lc.flux.value.min()

brightness_max = lc.flux.value.max()

# ----------------------------
# Light Curve
# ----------------------------

fig1, ax = plt.subplots(figsize=(10,5))

lc.plot(ax=ax)

plt.title("Light Curve")

plt.savefig(os.path.join(folder,"lightcurve.png"))

# ----------------------------
# Periodogram
# ----------------------------

periodogram = lc.to_periodogram()

best_period = periodogram.period_at_max_power

fig2, ax = plt.subplots(figsize=(10,5))

periodogram.plot(ax=ax)

plt.title("Periodogram")

plt.savefig(os.path.join(folder,"periodogram.png"))

# ----------------------------
# Folded
# ----------------------------

folded = lc.fold(period=best_period)

fig3, ax = plt.subplots(figsize=(10,5))

folded.plot(ax=ax)

plt.title("Folded Curve")

plt.savefig(os.path.join(folder,"foldedcurve.png"))

# ----------------------------
# Scientific Summary
# ----------------------------

summary = ""

if best_period.value < 1:
    summary = "Short-period variable or ultra-short period candidate."

elif best_period.value < 10:
    summary = "Periodic signal detected. Further investigation recommended."

else:
    summary = "Long-period variability detected."

# ----------------------------
# REPORT
# ----------------------------

report = os.path.join(folder,"report.txt")

with open(report,"w") as f:

    f.write("PROJECT ASTRA\n")
    f.write("="*40+"\n\n")

    f.write(f"Target : {selected_target}\n")
    f.write(f"Mission : TESS\n\n")

    f.write(f"Data Points : {points}\n")
    f.write(f"Observation Span : {time_span:.2f} days\n")
    f.write(f"Minimum Flux : {brightness_min}\n")
    f.write(f"Maximum Flux : {brightness_max}\n")
    f.write(f"Best Period : {best_period}\n\n")

    f.write("Scientific Interpretation\n")
    f.write("-------------------------\n")
    f.write(summary+"\n")

elapsed = time.time()-start_time

print("\n" + "="*60)
print("MISSION COMPLETE")
print("="*60)

print(f"""
Target               : {selected_target}
Data Points          : {points}
Observation Span     : {time_span:.2f} days
Best Period          : {best_period}
Mission Time         : {elapsed:.2f} seconds

Files Saved:
✔ Light Curve
✔ Periodogram
✔ Folded Curve
✔ Report

Results Folder:
{folder}
""")

plt.show()
