#==============================================
# TASK 1: HELLO
#==============================================
def hello():
    return "Hello!"

#print(hello())


#==============================================
# TASK 2: GREET
#==============================================
def greet(name):
    return f"Hello, {name}!"

#print(greet("Peter"))


#==============================================
# TASK 3: CALCULATOR
#==============================================
def calc(a, b, operator="multiply"):
    try:
        match operator:
            case "add":
                return a + b
            case "subtract":
                return a - b
            case "multiply":
                return a * b
            case "divide":
                return a / b
            case "modulo":
                return a % b
            case "int_divide":
                return a // b
            case "power":
                return a ** b
            case _:
                return f"Unknown operator: {operator}"
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return f"You can't {operator} those values!"


# print(calc(10, 5, "add"))       
# print(calc(10, 5, "subtract"))  
# print(calc(10, 5, "multiply"))  
# print(calc(10, 0, "divide"))    
# print(calc(10, 3, "int_divide"))
# print(calc(2, 8, "squareroot"))      
# print(calc("one", "two", "divide"))


#==============================================
# TASK 4: DATA TYPE CONVERSION
#==============================================
def data_type_conversion(value, data_type):
    try:
        match data_type:
            case "float":
                return float(value)
            case "str":
                return str(value)
            case "int":
                return int(value)
            case _: 
                return f"{data_type} is not a supported data type."
    except ValueError:
        return f"You can't convert {value} into a {data_type}."


# print(data_type_conversion("3.14", "float"))   
# print(data_type_conversion("3.14", "int"))
# print(data_type_conversion("42", "int"))       
# print(data_type_conversion(42, "str"))         
# print(data_type_conversion("abc", "int"))      
# print(data_type_conversion("5", "bool")) 


#==============================================
# TASK 5: GRADING SYSTEM WITH *ARGS
#==============================================
def grade(*args):
    try:
        avg = sum(args) / len(args)
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"
    except TypeError:
        return "Invalid data was provided."



#==============================================
# TASK 6: FOR LOOP
#==============================================
def repeat(string, count):
    new_string = ""
    for i in range(count):
        new_string += string
    return new_string

#print(repeat("beetlejuice ", 3))


#==============================================
# TASK 7: STUDENT SCORES WITH **KWARGS
#==============================================
def student_scores(score, **kwargs):
    match score:
        case "best":
            if len(kwargs) == 0:
                return "No scores provided"
            best_student = None
            best_score = 0
            for key, value in kwargs.items():
                if value > best_score:
                    best_score = value
                    best_student = key
            return best_student
        case "mean":
            if len(kwargs) == 0:
                return "No scores provided"
            total = 0
            for value in kwargs.values():
                total += value
            return total / len(kwargs) 


#print(student_scores("best", Peter=85, Paul=73, Mary=92))
#print(student_scores("mean", Peter=85, Paul=73, Mary=92))
#print(student_scores("best")) 
#print(student_scores("mean")) 


#==============================================
# TASK 8: TITLEIZE WITH STRINGS AND LIST OPS
#==============================================
def titleize(title):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    split_title = title.split()  

    new_title = []
    for i, word in enumerate(split_title):
        if i == 0 or i == len(split_title) - 1:
            new_title.append(word.capitalize())
        elif word.lower() in little_words:
            new_title.append(word.lower())
        else:
            new_title.append(word.capitalize())
    return " ".join(new_title)


#print(titleize("moby dick"))
#print(titleize("sound and fury"))
#print(titleize("War Of The Worlds"))
#print(titleize("THE HITCHHIKERS GUIDE"))


#==============================================
# TASK 9: HANGMAN
#==============================================
def hangman(secret, guess):
    result = []
    for letter in secret:
        if letter in guess:
            result.append(letter)
        else:
            result.append("_")
    return "".join(result)

#print(hangman("peace", "pc"))


#==============================================
# TASK 10: PIG LATIN
#==============================================
def pig_latin(string):
    vowels = ["a", "e", "i", "o", "u"]
    split_string = string.split()
    latin_words = []

    for word in split_string:
        if word[0] in vowels:
            latin_words.append(word + "ay")
        else:
            first_vowel = 0
            for i, letter in enumerate(word):
                if letter == "q" and i + 1 < len(word) and word[i + 1] == "u":
                    first_vowel = i + 2
                    break
                if letter in vowels:
                    first_vowel = i
                    break
            latin_words.append(word[first_vowel:] + word[:first_vowel] + "ay")
    return " ".join(latin_words)
    

#print(pig_latin("square pie guys"))
