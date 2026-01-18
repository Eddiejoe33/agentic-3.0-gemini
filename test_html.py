print("=== HTML Parser Test ===")
from html.parser import HTMLParser

class SimpleParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(f"Found tag: {tag}")
    
    def handle_data(self, data):
        if data.strip():
            print(f"Text: {data.strip()}")

parser = SimpleParser()
html = "<html><body><h1>Welcome</h1><p>This is a test.</p></body></html>"
print("Parsing HTML...")
parser.feed(html)
print("=== Test Complete ===")
