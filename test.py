# Change to trigger CodeSweep in GitHub
# Test file for AppScan CodeSweep

password = "SuperSecret123"  # hard-coded password

user_input = input("Enter a math expression: ")
result = eval(user_input)  # this is intentionally unsafe for testing

print("Result:", result)
