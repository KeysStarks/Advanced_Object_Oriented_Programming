# A class is a blueprint for creating objects.
# This Student class defines what every student object will look like and be able to do.
class Student:
    def __init__(self, name, email):
        # __init__ runs automatically when a new Student object is created.
        # 'self' refers to the specific object being created.
        self.name = name
        self.email = email
        self.grades = []     # starts an empty list
            
    def add_grade(self, grade):                  
        self.grades.append(grade) # .append() adds an item to the end of a list
            
    def average_grade(self):
        if len(self.grades) == 0:   # Guard clause: if no grades exist, return 0 to avoid dividing by zero
            return 0
        # sum() adds all values, len() counts them — dividing gives the average    
        return sum(self.grades) / len(self.grades)
        
    def display_info(self):         # f-strings let you embed variables directly inside a string using {}
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average Grade: {self.average_grade()}")
        
    # PART 4 - added directly to the class    
    def grades_tuple(self):
        # tuple() converts a list into a tuple.
        # Tuples look like lists but are IMMUTABLE — they cannot be changed after creation.
        # Use tuples when data should be locked/read-only. 
        return tuple(self.grades)
    
# ─────────────────────────────────────────────
# PART 2: Creating Objects (Instances)
# ─────────────────────────────────────────────

# Instantiating = creating a real object from the class blueprint.
# Each student is completely independent — their data doesn't affect each other.   
student1 = Student("Keishawn", "keishawnstarks@gmail.com")
student2 = Student("Keeter", "keeterlove@gmail.com")
student3 = Student("Julianna", "julianna22190@gmail.com")

# Calling the add_grade method on each student object to populate their grades list.
student1.add_grade(90)
student1.add_grade(79)
student2.add_grade(85)
student2.add_grade(81)
student3.add_grade(95)
student3.add_grade(78)

# Display info prints everything including the average (which calls average_grade internally)
student1.display_info()
student2.display_info()
student3.display_info()

# ─────────────────────────────────────────────
# PART 3: Dictionary & Set Integration
# ─────────────────────────────────────────────

# A dictionary maps keys to values — like a phonebook.
# Here we map each student's email (key) to their Student object (value).
# This lets us look up any student instantly by their email.
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3,    
}

def get_student_by_email(email):
    # .get() safely retrieves a value from a dictionary.
    # If the key doesn't exist, it returns None instead of crashing with a KeyError.
    # This is safer than student_dict[email] which would throw an error if not found.
    return student_dict.get(email)

# Testing the lookup function
print("\n--- Dictionary Lookup ---")
found = get_student_by_email("keishawnstarks@gmail.com")
if found:
    print(f"Found Student: {found.name}")
else:
    print(f"Student not found")
    
# A SET only stores UNIQUE values — duplicates are automatically removed.
# Here we gather every grade from every student into one flat set.
# If two students both scored 85, the set only keeps one 85.
all_grades = set()
for student in [student1, student2, student3]:
    for grade in student.grades:
        all_grades.add(grade)
        
print(f"\nAll unique grades across all students: {all_grades}")

# ─────────────────────────────────────────────
# PART 4: Tuple Practice
# ─────────────────────────────────────────────

print("\n--- Tuple Practice ---")
t = student1.grades_tuple()
print(f"{student1.name}'s grades as a tuple: {t}")

# Demonstrating immutability — tuples cannot be modified.
# We USE try/except to catch the error gracefully instead of crashing.
# TypeError is the specific error Python raises when you try to change a tuple.
try:
    t[0] = 999 # this will fail - tuples don't allow item assignment
except TypeError as e:
    print(f"Tuples are immutable - you cannot change them: {e}")
    
# ─────────────────────────────────────────────
# PART 5: List Operations
# ─────────────────────────────────────────────

print("\n--- List Operations ---")
for student in [student1, student2, student3]:
    # .pop() removes AND returns the last item in the list.
    # After this line, that grade is gone from student.grades permanently.
    removed = student.grades.pop()
    print(f"\n{student.name}:")
    print(f" Removed last grade: {removed}")
    
    # Index [0] accesses the first item, [-1] accesses the last item.
    # After popping, the list is one item shorter.
    print(f" First Grade: {student.grades[0]}")
    print(f" Last Grade: {student.grades[-1]}")
    
    # len() returns how many items are currently in the list
    print(f" Number of grades remaining: {len(student.grades)}")
    
    
# ─────────────────────────────────────────────
# PART 6: Bonus — Regex & Counting Grades Above 90
# ─────────────────────────────────────────────

# 're' is Python's built-in regular expressions module.
# Regular expressions are patterns used to match or validate strings.    
import re

print("\n--- Email Validation ---")

# This pattern means:
# \S+  = one or more non-whitespace characters (the username)
# @    = literal @ symbol
# \S+  = one or more non-whitespace characters (the domain)
# \.   = literal dot (we escape it with \ because . means "any character" in regex)
# \S+  = one or more non-whitespace characters (the extension like com, org)
email_pattern = r"\S+@\S+\.\S+"

for student in [student1, student2, student3]:
    # re.match() checks if the string matches the pattern
    # If it matches, it returns a match object (truthy). If not, returns None (falsy).
    if re.match(email_pattern, student.email):
        print(f"{student.name}'s email '{student.email}' is valid")
    else:
        print(f"{student.name}'s email '{student.email}' is INVALID")
        
        
print("\n--- Grades Above 90 ---")

# We need to re-add grades since Part 5 popped them
# (in a real app you wouldn't do this — good lesson in why pop() is destructive!)
student1.add_grade(90)
student1.add_grade(79)
student2.add_grade(85)
student2.add_grade(81)
student3.add_grade(98)
student3.add_grade(78)

# Nested loop: outer loop goes through each student,
# inner loop goes through each grade for that student.
# We count how many grades are strictly greater than 90.

count = 0
for student in [student1, student2, student3]:
    for grade in student.grades:
        if grade > 90:
            count += 1 # same as count = count + 1
            
print(f"Total grades above 90 across all students: {count}")







        
        