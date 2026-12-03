"""Examples of common Python string operations."""

text = "Python strings"

# Strings can use single, double, or triple quotes.
single_quoted = 'Hello'
double_quoted = "world"
multiline = """A string
can span multiple lines."""

# Concatenation and formatted strings.
greeting = single_quoted + ", " + double_quoted + "!"
print(greeting)
print(f"{text} has {len(text)} characters.")

# Indexing and slicing start at index 0.
print(text[0])       # P
print(text[-1])      # s
print(text[0:6])     # Python

# String methods return new strings; strings are immutable.
print(text.upper())
print("  hello  ".strip())
print("red,green,blue".split(","))
print("Python".replace("Python", "Learning"))

# Membership and escape characters.
print("strings" in text.lower())
print("Line one\nLine two")

#String formating
#combination of strings
age2 = 33
print(f"My age is {age2}")