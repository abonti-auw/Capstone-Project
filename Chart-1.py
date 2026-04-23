import pandas as pd
import matplotlib.pyplot as plt

bins=[0, 200000000, 400000000, 600000000, 800000000, 1000000]

df = pd.read_csv('spotify-2023.csv', encoding='latin1')

df = pd.read_csv('spotify-2023.csv', encoding='latin1')

streams = pd.to_numeric(df['streams'], errors='coerce')

streams = streams.dropna()

plt.figure(figsize=(8,5))
plt.hist(streams, bins=30)

plt.title("Histogram of Spotify Streams")
plt.xlabel("Number of Streams")
plt.ylabel("Frequency")

plt.show()