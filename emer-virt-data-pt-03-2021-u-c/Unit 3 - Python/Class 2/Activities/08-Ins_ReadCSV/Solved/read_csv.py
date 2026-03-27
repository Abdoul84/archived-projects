# First we'll import the os module
# This will allow us to create file paths across operating systems
import os

# Module for reading CSV files
import csv

location = "/Users/moz/emer-virt-data-pt-03-2021-u-c/Unit 3 - Python/Class 2/Activities/08-Ins_ReadCSV/"
csvpath = location + "\\" + "Resources\\accounting.csv"

# csvpath = os.path.join(location, 'Resources', 'accounting.csv')


"""
the reading of the file must be done within with open() statement. 
Outside of that block of code, the variable csvreader will not be useful 
because the file will be closed when the with open() block ends. 
working with the data outside of with open() is to append it to a list.
"""


# Method 1: Plain Reading of CSV files
with open(csvpath, 'r') as file:
    lines = file.read()
    print(lines)
    print(type(lines))


# Method 2: Improved Reading using CSV module

with open(csvpath, 'r') as file:

    # CSV reader specifies delimiter and variable that holds contents
    csvreader = csv.reader(file, delimiter=',')

    print(csvreader)

    # Read the header row first (skip this step if there is no header)
    csv_header = next(csvreader)
    print(f"CSV Header: {csv_header}")

    # Read each row of data after the header
    for row in csvreader:
        print(row[0])
