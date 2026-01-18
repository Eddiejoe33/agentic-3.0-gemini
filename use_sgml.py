print("=== Testing sgmllib ===")
import sgmllib

# Create a simple parser
class MySGMLParser(sgmllib.SGMLParser):
    def start_a(self, attrs):
        print("Found link:", attrs)
    def do_br(self, attrs):
        print("Found line break")

parser = MySGMLParser()
parser.feed('<a href="https://example.com">Link</a><br>')
print("=== sgmllib works! ===")
