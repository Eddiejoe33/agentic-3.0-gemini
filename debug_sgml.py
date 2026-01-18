import sgmllib
print("=== DEBUG SGML ===")
print("File location:", sgmllib.__file__)

print("\n=== ALL ATTRIBUTES ===")
for attr in dir(sgmllib):
    print(f"  {attr}")

print("\n=== TRYING TO CREATE PARSER ===")
# Try different possible class names
possible_classes = ['SGMLParser', 'Parser', 'TestParser', 'HTMLParser', 'XMLParser']

for class_name in possible_classes:
    if hasattr(sgmllib, class_name):
        print(f"Found {class_name}!")
        try:
            parser_class = getattr(sgmllib, class_name)
            parser = parser_class()
            print(f"  Successfully created {class_name} instance")
            break
        except Exception as e:
            print(f"  Failed to create: {e}")
    else:
        print(f"{class_name} not found")

print("\n=== MODULE INFO ===")
print("Module type:", type(sgmllib))
