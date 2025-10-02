def check_digit(num):
  """Checks if a number is single-digit, double-digit, or more.

  Args:
    num: The number to check.

  Returns:
    A string indicating whether the number is single-digit, double-digit, or more.
  """
  num_str = str(num)
  num_digits = len(num_str)

  if num_digits == 1:
    print("Single-digit")
  elif num_digits == 2:
    print("Double-digit")
  else:
    print("More than two digits")
    