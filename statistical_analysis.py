import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\HP\OneDrive\Attachments\Undergraduate-1\Introduction to Computing and Programming\Capstone Project\spotify-2023.csv"

df = pd.read_csv(file_path, encoding='latin1')

streams = pd.to_numeric(df['streams'], errors='coerce')

streams = streams.dropna()

mean_value = streams.mean()
print("Mean (Average Streams):", mean_value)

median_value = streams.median()
print("Median (Middle Value):", median_value)

mode_series = streams.mode()
if not mode_series.empty:
    print("Mode (Most Frequent Value):", mode_series[0])
else:
    print("Mode: No mode found")