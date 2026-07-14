#==============================================
# TASK 1: DIARY
#==============================================

import traceback

try:
    with open("diary.txt", "a") as diary:
        print("Enter your diary entries. Type 'done for now' when you are finished.")
        user_input = input("What happened today? ")
        while user_input != "done for now":
            diary.write(f'{user_input} \n')
            user_input = input("What else? ")
        diary.write("done for now \n")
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