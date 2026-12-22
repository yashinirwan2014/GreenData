import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/observations.csv")

print("ENVIRONMENTAL OBSERVATIONS")
print(data.head())

print("\nAVERAGE VALUE")
print(data["value"].mean())

print("\nHIGHEST VALUE")
print(data["value"].max())

print("\nLOWEST VALUE")
print(data["value"].min())

plt.plot(data["date"], data["value"], label="Observation")
plt.title("Environmental Observations")
plt.xlabel("Date")
plt.ylabel("Recorded Value")
plt.legend()
plt.show()

data.to_csv("environment_report.csv", index=False)
print("\nReport saved in environment_report.csv")
