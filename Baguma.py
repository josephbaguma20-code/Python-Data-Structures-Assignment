"""
Python Data Structures Assignment
Author: Baguma Joseph
Course: CIT2201
Instructor: Gabriel Ekodo
Date: 2nd April 2026
"""

import math
from datetime import datetime


# ERROR HANDLING FUNCTIONS FOR INPUT


def get_int(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Invalid input. Please enter an integer.")

def get_float(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Invalid input. Please enter a number.")


# Numeric Types 


# 1. Calculating the area of a circle given a radius
CONST_PI = 3.14159
rad_val = get_float("Enter radius: ")
circle_area = CONST_PI * (rad_val ** 2)
print(f"The area of the circle is: {circle_area:.2f}")

# 2. Converting Celsius to Fahrenheit
temp_c = get_float("Enter the temperature in Celsius: ")
temp_f = (temp_c * 9/5) + 32
print(f"{temp_c}°C is {temp_f}°F")

# 3. Check if a number is even or odd
num_input = get_int("Enter a number: ")
if num_input % 2 == 0:
    print(f"{num_input} is even")
else:
    print(f"{num_input} is odd")

# 4. Calculate 2^10 without pow()
power_result = 2 ** 10
print(f"2^10 is: {power_result}")

# 5. Take two float inputs and display only the integer part of their sum
flt_one = get_float("Enter first float: ")
flt_two = get_float("Enter second float: ")
flt_sum = flt_one + flt_two
print(f"Integer part of the sum: {int(flt_sum)}")

# 6. Tip Calculator
bill_val = get_float("Enter bill amount: ")
tip_rate = get_float("Enter tip percentage: ")
total_bill = bill_val + (bill_val * tip_rate / 100)
print(f"Total amount with tip: {total_bill:.2f}")

# 7. Round 12.34567 to two decimal places
num_val = 12.34567
rounded_val = round(num_val, 2)
print(f"Rounded number: {rounded_val}")

# 8. Swap two integers without a temporary variable
val_a = get_int("Enter value for a: ")
val_b = get_int("Enter value for b: ")
val_a, val_b = val_b, val_a
print(f"After swapping: a={val_a}, b={val_b}")

# 9. Floor Division & Remainder
print(f"100 // 7 = {100 // 7}, 100 % 7 = {100 % 7}")

# 10. Calculate age based on birth year
birth_yr = get_int("Enter your birth year: ")
current_yr = datetime.now().year
user_age = current_yr - birth_yr
print(f"You are {user_age} years old.")

# ===========================
# String Exercises
# ===========================

# 1. Reverse the string "Python Programming"
str_one = "Python Programming"
print(f"Reversed string: {str_one[::-1]}")

# 2. Check if "Logic" exists in a string
text_val = "Programming Logic is Fun"
print("The word 'Logic' exists." if "Logic" in text_val else "Not found")

# 3. Change case
text_case = "nDejje uNiversitY"
print("Lowercase:", text_case.lower())
print("Uppercase:", text_case.upper())

# 4. Extract Characters
alpha_str = "abcdefghijklmnopqrst"
print("First 5:", alpha_str[:5], "Last 5:", alpha_str[-5:])

# 5. Replace Spaces
sent_text = "This is a sample sentence"
print(sent_text.replace(" ", "_"))

# 6. Count 'a'
print("banana".count('a'))

# 7. Palindrome
user_text = input("Enter a string: ").strip()
if user_text.lower() == user_text[::-1].lower():
    print("It's a palindrome!")
else:
    print("Not a palindrome.")

# 8. Concatenate
str_a = "Year"
str_b = "2"
str_c = "Semester"

result_f = f"{str_a} {str_b} {str_c}"
print(result_f)

result_join = " ".join([str_a, str_b, str_c])
print(result_join)

result_plus = str_a + " " + str_b + " " + str_c
print(result_plus)


# 9. Split String
print("Civil,Mechanical,Electrical".split(","))

# 10. f-string
course_code = "CIT2201"
course_unit = 3

print(f"The course code is {course_code} and the unit is {course_unit}")

# ===========================
# List Exercises
# ===========================

# 1. Append item
codes_list = ["CS101", "MATH201", "PHY301", "ENG102", "HIST210"]
codes_list.append("CSC1101")
print(codes_list)

# 2. Insert item
codes_list.insert(2, "Engineering")
print(codes_list)

# 3. Remove item
list_items = ["A", "B", "C", "D", "E"]

try:
    removed_item = list_items.pop(2)
    print("Removed with pop:", removed_item)
    print("List after pop:", list_items)
except IndexError:
    print("List is too short to pop index 2.")

list_items = ["A", "B", "C", "D", "E"]

try:
    remove_val = list_items[2]
    list_items.remove(remove_val)
    print("Removed with remove():", remove_val)
    print("List after remove():", list_items)
except IndexError:
    print("List is too short to access index 2.")
except ValueError:
    print("Value not found in list when attempting remove().")

# 4. Replace value
num_list = [10, 20, 30, 40, 50]
num_list[2] = 35
print(num_list)

# 5. Sort names
name_list = ["Joseph", "Gabriel", "Adam"]
name_list.sort(reverse=True)
print(name_list)

# 6. Matrix access
matrix_val = [[1, 2], [3, 4]]
print(matrix_val[1][0])

# 7. Middle elements
print([1, 2, 3, 4, 5, 6, 7][2:5])

# 8. Max and Min
val_list = [5, 10, 3, 8, 2]
print(max(val_list), min(val_list))

# 9. Combine lists
print([1, 2, 3] + [4, 5, 6])

# 10. Clear list
temp_list = [1, 2, 3]
temp_list.clear()
print(temp_list)

# ===========================
# Dictionary Exercises
# ===========================

# 1. Create dictionary
dict_course = {"code": "CS101", "name": "Intro", "CU": 3}
print(dict_course)

# 2. Update CU
dict_course["CU"] = 4

# 3. Add lecturer
dict_course["Lecturer"] = "Dr. Smith"
print(dict_course)

# 4. Keys and values
print(dict_course.keys(), dict_course.values())

# 5. Check key
print("Semester" in dict_course)

# 6. Delete key
dict_course.pop("Lecturer")
print(dict_course)

# 7. Squares dictionary
print({x: x**2 for x in range(1, 6)})

# 8. Merge dictionaries
merged_dict = {"a": 1} | {"b": 2}
print(merged_dict)

# 9. Safe get
print(merged_dict.get("z", "Key not found"))

# 10. Second dictionary name
course_list = [
    {"code": "EMT1101", "name": "Mathematics I", "CU": 3},
    {"code": "ENG1101", "name": "Communication Skills", "CU": 2},
    {"code": "ELE1201", "name": "Basic Electronics", "CU": 3},
]

print(course_list[1]["name"])

# ===========================
# Tuples and Sets Exercises
# ===========================

tuple_val = (1, 2, 3)
try:
    tuple_val[0] = 10
except TypeError:
    print("Tuples are immutable")

id_val, code_val = (101, "EMT")
print(id_val, code_val)

print(set([1, 2, 2, 3, 4, 4]))

print({1, 2, 4} | {2, 3, 5})

set_a = {101, 102, 103, 110}
set_b = {104, 110, 115, 102}

common_set = set_a.intersection(set_b)
print("Common IDs:", common_set)

common_set2 = set_a & set_b
print("Common IDs (using &):", common_set2)

print({1, 2}.issubset({1, 2, 3}))

print(len((1.4, 2.3, 3.2, 4.0, 5.5, 6.4, 7.3, 8.2, 9.1, 10.0)))

tuple_two = (1, 2, 3)
temp_conv = list(tuple_two)
temp_conv.append(4)
print(tuple(temp_conv))

print(set("MISSISSIPPI"))

frozen_set = frozenset([101, 102, 103])
print("frozenset:", frozen_set)

fs_a = frozenset([101, 102, 103])
fs_b = frozenset([102, 104])
print("intersection:", fs_a & fs_b)
print("union:", fs_a | fs_b)

dict_fs = {fs_a: "group A"}
print("dict lookup:", dict_fs[fs_a])

# ===========================
# Advanced Nested Data Structures
# ===========================

course_data = [
    {"year": 1, "sem": 1, "courses": ["EMT1101 Math", "ENG1101 Comm"]},
    {"year": 1, "sem": 2, "courses": ["EMT1201 Math II", "ELE1201 Systems"]}
]

print(course_data[1]["courses"][1])

for entry in course_data:
    for crs in entry["courses"]:
        print(crs)

print(sum(len(entry["courses"]) for entry in course_data))

for entry in course_data:
    if entry["sem"] == 2:
        entry["courses"].append("DME1301 Workshop")

course_map = {}
for entry in course_data:
    for crs in entry["courses"]:
        code_part, name_part = crs.split(" ", 1)
        course_map[code_part] = name_part
print(course_map)

print([entry["year"] for entry in course_data])

for entry in course_data:
    if len(entry["courses"]) > 5:
        print(entry["year"], entry["sem"])

for entry in course_data:
    for crs in entry["courses"]:
        print(tuple(crs.split(" ", 1)))

def find_course(search_code):
    for entry in course_data:
        for crs in entry["courses"]:
            if crs.startswith(search_code):
                return entry["year"], entry["sem"]
    return None

print(find_course("ELE1201"))

for entry in course_data:
    entry["total cu"] = 0

print(course_data)
