# Store the file path associated with the file (note the backslash may be OS specific)
##Windows machines will often use forward slashes to separate folders while Mac devices will use backslashes.

file = "C:/Users/amang/Desktop/DataViz-Lesson-Plans/01-Lesson-Plans/03-Python/2/Activities/05-Ins_BasicRead/Resources/input.txt"

# file = "C://Users//amang//Desktop//DataViz-Lesson-Plans//01-Lesson-Plans//03-Python//2//Activities//05-Ins_BasicRead//Resources//input.txt"
# file = "C:\\Users\\amang\\Desktop\\DataViz-Lesson-Plans\\01-Lesson-Plans\\03-Python\\2\\Activities\\05-Ins_BasicRead\\Resources\\input.txt"

# file = "C:\\Users\\amang\\Desktop\\DataViz-Lesson-Plans\\01-Lesson-Plans\\03-Python\\2\\Activities\\05-Ins_BasicRead\\Resources"


# The with statement is simply saying that, for as long as we are dealing with the code within the following block, 
# save the text variable. 
# Once the code block has completed, the text variable will be "cleaned up" and removed to save memory.

# Open the file in "read" mode ('r') and store the contents in the variable "text"
# The function can be specified with ‘r’, ‘w’, or ‘rw’, in order to only read, only write, or performed both operations. 
with open(file, 'r') as text:

    # This stores a reference to a file stream
    print(text)

    # Store all of the text inside a variable string called "lines"
    lines = text.read()

    # Print the contents of the text file
    print(lines)
