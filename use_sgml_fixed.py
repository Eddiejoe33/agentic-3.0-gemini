print("=== Testing sgmllib ===")
import sgmllib

# The class might be called just 'SGMLParser' or something else
# Let's try common names

# Try option 1: TestParser (common in some versions)
try:
    parser = sgmllib.TestParser()
    print("Using TestParser")
except:
    pass

# Try option 2: SGMLParser
try:
    parser = sgmllib.SGMLParser()
    print("Using SGMLParser")
except:
    pass

# Try option 3: Check what's available
print("\nAvailable parser classes:")
for item in dir(sgmllib):
    if 'Parser' in item:
        print(f"  - {item}")

print("\n=== Module loaded successfully ===")
