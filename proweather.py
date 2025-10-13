import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load the CSV data
data = pd.read_csv('weather_data.csv', parse_dates=['Date'])

# 2. Basic analysis
print("Weather Data Summary:")
print(data.describe())  # Statistics like mean, min, max

# Average temperature and humidity
avg_temp = data['Temperature'].mean()
avg_humidity = data['Humidity'].mean()
print(f"\nAverage Temperature: {avg_temp:.2f}°C")
print(f"Average Humidity: {avg_humidity:.2f}%")

# Days with rainfall
rainy_days = data[data['Rainfall'] > 0]
print(f"\nNumber of Rainy Days: {len(rainy_days)}")

# 3. Visualization

# a) Temperature over time
plt.figure(figsize=(10,5))
plt.plot(data['Date'], data['Temperature'], marker='o', color='orange')
plt.title('Temperature Over Time')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.grid(True)
plt.xticks(rotation=45)
plt.show()

# b) Humidity over time
plt.figure(figsize=(10,5))
plt.plot(data['Date'], data['Humidity'], marker='s', color='blue')
plt.title('Humidity Over Time')
plt.xlabel('Date')
plt.ylabel('Humidity (%)')
plt.grid(True)
plt.xticks(rotation=45)
plt.show()

# c) Rainfall bar chart
plt.figure(figsize=(10,5))
plt.bar(data['Date'], data['Rainfall'], color='green')
plt.title('Rainfall Over Time')
plt.xlabel('Date')
plt.ylabel('Rainfall (mm)')
plt.xticks(rotation=45)
plt.show()

# d) Correlation heatmap (requires seaborn)
import seaborn as sns
plt.figure(figsize=(6,5))
sns.heatmap(data[['Temperature','Humidity','Rainfall','WindSpeed']].corr(), annot=True, cmap='coolwarm')
plt.title('Weather Data Correlation')
plt.show()
