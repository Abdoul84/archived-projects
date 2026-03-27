import os
import csv

cereal_csv = os.path.join("..", "Resources", "cereal.csv")

#cereal_csv = "C:\\Users\\amang\\Desktop\\DataViz-Lesson-Plans\\01-Lesson-Plans\\03-Python\\3\\Activities\\01-Stu_CerealCleaner\\Resources\\cereal.csv"

# Open and read csv
with open(cereal_csv) as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=",")

    # Read the header row first (skip this part if there is no header)
    csv_header = next(csv_file)
    print(f"Header: {csv_header}")

    # Read through each row of data after the header
    for row in csv_reader:

        # Convert row to float and compare to grams of fiber
        if float(row[7]) >= 5:
            print(row)



