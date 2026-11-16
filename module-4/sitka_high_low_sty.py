import csv
from datetime import datetime

from matplotlib import pyplot as plt

filename = 'sitka_weather_2018_simple.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    # Get dates and high and low temperatures from this file.
    dates, highs, lows = [], [], []
    for row in reader:
        current_date = datetime.strptime(row[2], '%Y-%m-%d')
        dates.append(current_date)
        high = int(row[5])
        highs.append(high)
        # Get the daily low temperature.
        low = int(row[6])
        lows.append(low)


while True:
    # Display the temperature selection menu.
    print("\nSitka Weather - 2018")
    print("1. High Temperatures")
    print("2. Low Temperatures")
    print("3. Exit")
    choice = input("Enter your choice (1-3): ")
    if choice == "3":
        print("Thank you for using the Sitka Weather Program. Goodbye!")
        break
    elif choice not in ("1", "2"):
        print("Invalid selection. Please choose 1, 2, or 3.")
    elif choice == "1":
        print("Displaying high temperatures...")

        # Create and display the high-temperature graph.
        fig, ax = plt.subplots()
        ax.plot(dates, highs, c='red')

        # Format plot.
        plt.title("Daily high temperatures - 2018", fontsize=24)
        plt.xlabel('', fontsize=16)
        fig.autofmt_xdate()
        plt.ylabel("Temperature (F)", fontsize=16)
        plt.tick_params(axis='both', which='major', labelsize=16)

        plt.show()
    elif choice == "2":
        print("Displaying low temperatures...")

        # Create and display the low-temperature graph.
        fig, ax = plt.subplots()
        ax.plot(dates, lows, c='blue')

        # Format the low-temperature graph.
        plt.title("Daily low temperatures - 2018", fontsize=24)
        plt.xlabel('', fontsize=16)
        fig.autofmt_xdate()
        plt.ylabel("Temperature (F)", fontsize=16)
        plt.tick_params(axis='both', which='major', labelsize=16)

        plt.show()
        