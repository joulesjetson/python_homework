#==============================================
# TASK 2: READ CSV
#==============================================
import csv
import traceback

def read_employees():
    employee_dict = {}
    employee_list = []

    try:
        with open("../csv/employees.csv", "r") as file:
            reader = csv.reader(file)
            for i, row in enumerate(reader):
                if i == 0:
                    employee_dict["fields"] = row
                else:
                    employee_list.append(row)
        employee_dict["rows"] = employee_list
        return employee_dict

    except Exception as e:
       trace_back = traceback.extract_tb(e.__traceback__)
       stack_trace = list()
       for trace in trace_back:
          stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
       print(f"Exception type: {type(e).__name__}")
       message = str(e)
       if message:
          print(f"Exception message: {message}")
       print(f"Stack trace: {stack_trace}")


employees = read_employees()
print(employees)


#==============================================
# TASK 3: FIND COLUMNN INDEX
#==============================================
def column_index(header):
    col = employees["fields"].index(header)
    return col 

employee_id_column = column_index("employee_id")


#==============================================
# TASK 4: FIND FIRST NAME
#==============================================
def first_name(row_num):
    col = column_index("first_name")
    name = employees["rows"][row_num][col]
    return name 


#==============================================
# TASK 5: FIND EMPLOYEE
#==============================================
def employee_find(employee_id):
    def employee_match(row):
        return int(row[employee_id_column]) == employee_id
    matches = list(filter(employee_match, employees["rows"]))
    return matches


#==============================================
# TASK 6: FIND EMPLOYEE WITH LAMBDA
#==============================================
def employee_find_2(employee_id):
   matches = list(filter(lambda row : int(row[employee_id_column]) == employee_id , employees["rows"]))
   return matches


#==============================================
# TASK 7: SORT BY LAST NAME
#==============================================
def sort_by_last_name():
    employees["rows"].sort(key = lambda row : row[column_index("last_name")])
    return employees["rows"]

print(employees)


#==============================================
# TASK 8: EMPLOYEE DICT
#==============================================
def employee_dict(row):
    keys = employees["fields"]
    values = row
    new_dict = dict(zip(keys, values))
    del new_dict["employee_id"]
    return new_dict

d = employee_dict(employees["rows"][0])
print(d)


#==============================================
# TASK 9: DICT OF DICTS
#==============================================
def all_employees_dict():
    dict_of_dicts = {}
    for row in employees["rows"]:
        dict_of_dicts[row[employee_id_column]] = employee_dict(row)
    return dict_of_dicts

all_employees = all_employees_dict()   
print(all_employees) 


#==============================================
# TASK 10: USE OS MODULE
#==============================================
import os 

def get_this_value():
    return os.getenv("THISVALUE")


#==============================================
# TASK 11: CREATE MODULE
#==============================================
import custom_module

def set_that_secret(secret):
    custom_module.set_secret(secret)

set_that_secret("shh.. my secret")
print(custom_module.secret)


#==============================================
# TASK 12: READ MINUTES.CSV
#==============================================
def read_csv(csv_file):
    with open(csv_file, "r") as file:
        reader = csv.reader(file)
        new_dict = {}
        new_list = []
        for i, row in enumerate(reader):
            if i == 0:
                new_dict["fields"] = row 
            else:
                new_list.append(tuple(row))
    new_dict["rows"] = new_list
    return new_dict 

def read_minutes():
    minutes1 = read_csv("../csv/minutes1.csv")
    minutes2 = read_csv("../csv/minutes2.csv")
        
    return minutes1, minutes2

minutes1, minutes2 = read_minutes()
print(minutes1)
print(minutes2)


#==============================================
# TASK 13: CREATE MINUTES_SET
#==============================================
def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])
    new_set = set1 | set2

    return new_set

minutes_set = create_minutes_set()


#==============================================
# TASK 14: CONVERT TO DATETIME
#==============================================
from datetime import datetime

def create_minutes_list():
    new_list = list(minutes_set)
    converted_list = list(map(lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")), new_list))

    return converted_list

minutes_list = create_minutes_list()
print(minutes_list)


#==============================================
# TASK 15: WRITE SORTED LIST
#==============================================
def write_sorted_list():
    minutes_list.sort(key=lambda x: x[1])
    sorted_list = list(map(lambda x: (x[0], datetime.strftime(x[1], "%B %d, %Y")), minutes_list))

    with open("./minutes.csv", "w") as file:
        writer = csv.writer(file)
        writer.writerow(minutes1["fields"])
        for row in sorted_list:
            writer.writerow(row)

    return sorted_list 

check_sorted_list = write_sorted_list()











