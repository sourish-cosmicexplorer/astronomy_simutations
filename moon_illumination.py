import csv
import matplotlib.pyplot as plt

# 1. Create empty lists to hold the data from your sheet
days = []
illumination = []

# 2. Open your desktop CSV file and read the rows
# (Make sure this file is saved on your Desktop!)
with open('lunar_data.csv', mode='r') as file:
    reader = csv.reader(file)
    next(reader)  # This skips the header row (like 'Day', 'Phase')
    
    for row in reader:
        # row[0] is the first column (Day Number), row[1] is the second column (Illumination %)
        days.append(int(row[0]))
        illumination.append(float(row[1]))

print("Data successfully loaded from your spreadsheet!")

# 3. Plot your Pune Lunar Phase graph
plt.plot(days, illumination, marker='o', color='darkblue', linestyle='-', linewidth=2)

# 4. Add scientific formatting to make it look professional
plt.title("Lunar Illumination Decay Curve (Pune Observations)", fontsize=12)
plt.xlabel("Observation Timeline (Day Number)", fontsize=10)
plt.ylabel("Moon Illumination Percentage (%)", fontsize=10)
plt.grid(True, linestyle='--', alpha=0.5)

# 5. Tell your computer to pop open the window with your chart!
plt.show()
