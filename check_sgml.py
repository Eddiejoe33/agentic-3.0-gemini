import sgmllib
print("All attributes in sgmllib:")
print(dir(sgmllib))
print("\nLooking for parser classes...")
for attr in dir(sgmllib):
    if 'Parser' in attr or 'parser' in attr.lower():
        print(f"Found: {attr}")
