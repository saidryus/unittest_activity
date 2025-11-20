class StringTest:
    
    def __init__ (self, text=""):
        self.text=text
        
    def reverse(self, s=None):

        if s is not None:
            string_to_reverse = s
        else:

            string_to_reverse = self.text
        reversed_string = string_to_reverse[::-1]
        return reversed_string
    
    def set_text(self, new_text):
        self.text = new_text

    