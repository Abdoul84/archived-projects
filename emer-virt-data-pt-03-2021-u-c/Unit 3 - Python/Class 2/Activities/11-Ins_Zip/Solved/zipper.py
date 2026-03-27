import csv
import os

# Three Lists
indexes = [1, 2, 3, 4]
employees = ["Michael", "Dwight", "Meredith", "Kelly"]
department = ["Boss", "Sales", "Sales", "HR"]

# Zip all three lists together into tuples. By zipping these lists together, there is now a single joined list 
# whose indexes reference all three of the lists inside.
# Zipped listed are turned into iterator objects which are similar to tuples, 
#but once they are iterated over they are empty. This means each zipped object can only be used once. 
#For example, you can write the zipped object to a CSV or print to the terminal, but not both.

roster = zip(indexes, employees, department)
# list(roster)


# save the output file path
output_file = os.path.join("output33.csv")

# open the output file, create a header row, and then write the zipped object to the csv
with open(output_file, "w", newline='') as datafile:
    writer = csv.writer(datafile)

    writer.writerow(["Index", "Employee", "Department"])

    writer.writerows(roster)


# # to print out to terminal:
# #comment out above code and run the code below
# for employee in roster:
#     print(employee)
