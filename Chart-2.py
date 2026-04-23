import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\HP\OneDrive\Attachments\Undergraduate-1\Introduction to Computing and Programming\Capstone Project\spotify-2023.csv"

df = pd.read_csv(file_path, encoding='latin1')

if 'streams' not in df.columns:
    raise ValueError("Column 'streams' not found in dataset")

df['streams'] = df['streams'].astype(str).str.replace(',', '', regex=True)
streams = pd.to_numeric(df['streams'], errors='coerce').dropna()

bins = [0, 200000000, 400000000, 600000000, 800000000, 1000000000]

categories = pd.cut(streams, bins=bins)

freq = categories.value_counts().sort_index()

plt.figure(figsize=(10, 6))
freq.plot(kind='bar', color='skyblue', edgecolor='black')

plt.title("Bar Chart of Stream Ranges")
plt.xlabel("Stream Intervals")
plt.ylabel("Frequency")

plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.show()