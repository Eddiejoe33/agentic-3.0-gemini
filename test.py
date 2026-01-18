
# Step 2: In the nano editor, type your Python code:
from html.parser import HTMLParser

class TestParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(f"Found tag: {tag}")

parser = TestParser()
parser.feed("<html><body><p>Hello World</p></body></html>")
print("Test completed successfully!")

# Step 3: Save and exit nano:
# Press Ctrl+X, then Y, then Enter

# Step 4: Run the file:
python3 test.py

