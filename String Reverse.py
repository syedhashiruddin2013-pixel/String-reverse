class StringReverse:
    def __init__(self,text):
        self.text=text

    def reverse(self):
        return self.text[::-1]
    
# Example Usage
word=StringReverse("hello world")
print("Original String:", word.text)
print("Reversed String:", word.reverse())