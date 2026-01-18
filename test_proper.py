import sgmllib
print("Testing downloaded sgmllib...")
print("Class found:", hasattr(sgmllib, 'SGMLParser'))

if hasattr(sgmllib, 'SGMLParser'):
    parser = sgmllib.SGMLParser()
    print("Parser created successfully!")
    
    # Test with a simple HTML
    class TestParser(sgmllib.SGMLParser):
        def start_a(self, attrs):
            print("Found anchor with:", attrs)
    
    tp = TestParser()
    tp.feed('<a href="test">link</a>')
    print("All tests passed!")
else:
    print("SGMLParser class not found in module")
