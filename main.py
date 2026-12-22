import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/observations.csv")

# Select rainfall records using Boolean indexing.
rainfall = data[data["category"] == "rainfall"]

print("RAINFALL RECORDS")
print(rainfall)

if len(rainfall) > 0:
    print("Average rainfall:", rainfall["value"].mean())
    print("Highest rainfall:", rainfall["value"].max())
    print("Lowest rainfall:", rainfall["value"].min())

    plt.plot(rainfall["date"], rainfall["value"], label="Rainfall")
    plt.title("Rainfall Observations")
    plt.xlabel("Date")
    plt.ylabel("Rainfall in mm")
    plt.legend()
    plt.show()

data.to_csv("environment_report.csv", index=False)
print("Report saved in environment_report.csv")
