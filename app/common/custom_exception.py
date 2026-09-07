import sys #imports python module for system level information like file name, number
''' sys is for interacting with the Python interpreter/runtime while os is for interacting with the operating system.

os: files, folders, paths, environment variables, operating system commands
sys: Python version, command-line arguments, program exit, module search paths, interpreter settings 
A module is a file/library that contains reusable Python code

'''
class CustomException(Exception): #inherits python built-in Exception class
    def __init__(self, message: str, error_detail: Exception = None): #constructor method of class
        #A constructor method is a special method in a class that runs automatically when you create an object.
        # It is mainly used to initialize object attributes. So simply: a constructor prepares a new object with its starting values

        self.error_message = self.get_detailed_error_message(message, error_detail)
        super().__init__(self.error_message) #calls constructor method of parent Exception class. It tells Python: “This custom error is still a real Exception”

    @staticmethod  # means the method below does not need access to the object instance through self
    def get_detailed_error_message(message, error_detail):
        _, _, exc_tb = sys.exc_info() # returns 3 values exception type, exception value, traceback object
        file_name = exc_tb.tb_frame.f_code.co_filename if exc_tb else "Unknown File"
        line_number = exc_tb.tb_lineno if exc_tb else "Unknown Line"
        return f"{message} | Error: {error_detail} | File: {file_name} | Line: {line_number}"

    def __str__(self): # __str__ defines how an object should look when you print it 
        return self.error_message


'''
A class is a blueprint for creating objects.
An object is a specific thing/instance created from a class
In this case, CustomException is a blueprint for creating custom error objects.
Classes are useful because they let you group related data and behavior together

Inheritance means one class gets behavior from another class.
Here, CustomException inherits from Exception.
That means your custom error can be used like any normal Python exception.


self refers to the current object.
When you create a CustomException, self represents that specific exception object.
It allows the object to store its own data

Type hints show what type of data a parameter should receive e.g message: str, error_detail: Exception = None


A static method belongs to the class, but it does not need access to self.
Here, get_detailed_error_message() is static because it only formats error details. It does not need access or to modify the object directly.
It only takes the message and error detail, gets traceback information, and returns a formatted error string


super() is used to call a method from the parent class.
Here, it calls the parent Exception constructor so that CustomException behaves like a real Python exception.
This allows us to use it with raise, try, and except like any built-in Python error, 
while still adding our own custom error message format.

F-strings allow you to insert variables directly into strings

This file creates a reusable custom exception for your project.
Its job is to make errors more informative by showing:

'''

