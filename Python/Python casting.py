"""Python casting: convert values between built-in types."""

# Convert strings to numbers
age = int("25")
price = float("19.99")

# Convert numbers and other values to strings or booleans
message = str(age)       # "25"
is_active = bool(1)      # True

# int() truncates a float toward zero; it does not round.
count = int(3.8)         # 3

# Convert an iterable to a list or tuple
characters = list("cat")  # ['c', 'a', 't']

#tuples 
coordinates = tuple([4, 7])

# Invalid text-to-number conversions raise ValueError.
try:
	number = int("hello")
except ValueError:
	number = None

print(age, price, message, is_active, coordinates[1])
