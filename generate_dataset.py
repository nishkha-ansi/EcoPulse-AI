import numpy as np
import pandas as pd

# Make the results reproducible
np.random.seed(42)

# Number of IoT sensor records
n = 2000

# Generate synthetic IoT data
voltage = np.random.uniform(3.0, 4.2, n)
current = np.random.uniform(10, 250, n)
temperature = np.random.uniform(20, 50, n)
battery_level = np.random.uniform(5, 100, n)
active_time = np.random.uniform(1, 60, n)

# Calculate energy consumption in Wh
energy = voltage * (current / 1000) * (active_time / 60)

# Create dataset
data = pd.DataFrame({
    "Voltage_V": voltage,
    "Current_mA": current,
    "Temperature_C": temperature,
    "Battery_Level_Percent": battery_level,
    "Active_Time_Min": active_time,
    "Energy_Consumption_Wh": energy
})

# Save the dataset
data = data.round(4)
data.to_csv("dataset.csv", index=False)

print("EcoPulse AI dataset created successfully!")
print("Total records:", len(data))
print(data.head())