#==============================================
# TASK 3: LIST COMPREHENSIONS
#==============================================
import csv

with open("../csv/employees.csv", "r") as file:
    reader = csv.reader(file)
    my_list = [row for row in reader]
    names_list = [f"{name[1]} {name[2]}" for name in my_list[1:]]
    names_with_e = [name for name in names_list if "e" in name.lower()]

print(names_list)
print(names_with_e)