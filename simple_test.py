import sgmllib

# Try to use basic functions
print("Testing basic functions...")

# Check if we can parse simple HTML
html = '<a href="test">link</a>'

# Some versions have parse() function
if hasattr(sgmllib, 'parse'):
    print("Using parse() function")
    result = sgmllib.parse(html)
    print("Result:", result)
else:
    print("parse() not found")

# List all available functions
print("\nAvailable functions:")
for func in dir(sgmllib):
    if not func.startswith('_'):  # Skip private methods
        print(f"  {func}")
