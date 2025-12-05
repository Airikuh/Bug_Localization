Open a command prompt, and navigate to the folder containing the code, Bug File, and Source Code Files by using the cd command, followed by the file path.

To Run: Ensure that python is enabled on your device. If not, to download the program by following the instructions on the Python webpage: https://docs.python.org/3/using/windows.html.

In the command prompt, type: 
python hw3.1.py



Note: Please give it a moment, as it has to iterate through all the source code files. 


Note: There was a mistake in the Java File: 
CIS580_Assignment_BugLocalization\sourceFile_aspectj\org.aspectj\tests\bugs\d43a391 decwStringsErroneous.java

There was not a closure for a comment, which affected the aspect WarningAspect function, as the ending closure bracket for that function was affected by the missing '*/' that completes multi-line comments. I added the missing comment end so the function could be read by the compiler. 