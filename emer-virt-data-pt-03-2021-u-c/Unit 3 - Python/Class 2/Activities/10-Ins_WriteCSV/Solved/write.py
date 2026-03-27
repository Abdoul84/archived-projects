# Dependencies
import os
import csv

# Specify the file to write to
# location = "C:\\Users\\amang\\Desktop\\DataViz-Lesson-Plans\\01-Lesson-Plans\\03-Python\\2\\Activities"
# output_path = os.path.join(location, "10-Ins_WriteCSV","output", "new.csv")

output_path = "C:\\Users\\amang\\Desktop\\DataViz-Lesson-Plans\\01-Lesson-Plans\\03-Python\\2\\Activities\\10-Ins_WriteCSV\\output\\new4.csv"

# Open the file using "write" mode. Specify the variable to hold the contents
# with open(output_path, 'w', newline='') as csvfile:
with open(output_path, 'w',newline='') as csvfile:


    # Initialize csv.writer
    csvwriter = csv.writer(csvfile, delimiter=',')

    # Write the first row (column headers)
    csvwriter.writerow(['First Name', 'Last Name', 'SSN'])

    # Write the second row
    csvwriter.writerow(['Caleb', 'Frost', '505-80-2901'])




