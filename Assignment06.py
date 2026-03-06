# ------------------------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions with structured error handling
# Change Log: (Who, When, What)
#   MelissaGO,3/3/2026,Created Script
# ------------------------------------------------------------------------------------------ #
import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''

FILE_NAME: str = "Enrollments.json"

# Define the Data Variables and constants
students: list = []  # a table of student data
menu_choice: str   # Hold the choice made by the user.
file = None


class FileProcessor:
    @staticmethod
    def read_data_from_file(file_name: str, student_data:list):
        """
        This function reads data from a json file and loads it into a list of dictionary rows then returns the list filled with student data.

        ChangeLog: (Who, When, What)
        MelissaGO,3/3/2026,Created Function

        :param file_name: string data with name of file to read from

        :return: list
        """

        file = None

        try:
            file = open(file_name, "r")
            student_data = json.load(file)
            file.close()
        except Exception as e:
            IO.output_error_messages(message="There was a problem with reading the file")
        finally:
        # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()
        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data:list):
        """
        This function writes data to a json file with data from a list of dictionary rows

        ChangeLog: (Who, When, What)
        MelissaGO,3/3/2026,Created Function

        :param file_name: string data with name of file to write to
        :param student_data: list of dictionary rows to be writen to the file

        :return: None
        """
        file = None

        try:
            file = open(FILE_NAME, "w")
            json.dump(student_data, file, indent=2)
            #file.close()
            IO.output_student_courses(student_data=student_data)
        except Exception as e:
            message = "There was a problem with writing to the file.\n"
            IO.output_error_messages(message=message)
        finally:
            if file is not None and file.closed == False:
                file.close()

class IO:
    """
    A collection of presentation layer functions that manage user input and output

    ChangeLog: (Who, When, What)
    MelissaGO,3/3/2026,Created Class
    """
    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """
        This function displays a custom error messages to the user

        ChangeLog: (Who, When, What)
        MelissaGO,3/3/2026,Created Function

        :param message: string with message data to display
        :param error: Exception object with technical message to display

        :return: None
        """
        print(message, end="\n\n")
        if error is not None:
            print("--Technical Error Message--")
            print(error, error.__doc__, type(error), sep='\n')


    @staticmethod
    def output_menu (menu: str):
        """
        This function displays the menu of choices to user

        ChangeLog: (Who, When, What)
        MelissaGO,3/3/2026,Created Function

        :return: None
        """
        print(menu)
        print()

    @staticmethod
    def input_menu_choice():
        """
        This function obtains a menu choice from the user

         ChangeLog: (Who, When, What)
         MelissaGO,3/3/2026,Created Function

         :return: string with the users choice
         """
        choice = None
        try:
            choice = input("Enter your menu choice number: ")
            if choice not in ("1", "2", "3","4"):
                raise Exception ("Please only choose option 1, 2, 3, or 4")
        except Exception as e:
                IO.output_error_messages(e.__str__())

        return choice

    @staticmethod
    def output_student_courses(student_data: list):
        """
        This function displays the student and course names to user

        ChangeLog: (Who, When, What)
        MelissaGO,3/3/2026,Created Function

        :param student_data: list of dictionary rows to be displayed

        :return: None
        """
        for student in student_data:
            print(f'Student {student["FirstName"]} {student["LastName"]} '
                  f'is enrolled in {student["CourseName"]}')

    @staticmethod
    def input_student_data(student_data: list):
        """
        This function obtains the student's first name and last name with course name from the user

        ChangeLog: (Who, When, What)
        MelissaGO,3/3/2026,Created Function

        :param student_data: list of dictionary rows to be filled with input data

        :return: list
        """
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should only contain letters.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should only contain letters.")
            course_name = input("Please enter the name of the course: ")
            student = {"FirstName": student_first_name,
                        "LastName": student_last_name,
                        "CourseName": course_name}
            student_data.append(student)
            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")
        except ValueError as e:
             IO.output_error_messages(message="The entered data is in the incorrect format.", error=e)
        except Exception as e:
             IO.output_error_messages(message="There was a problem with reading the entered data.", error=e)
        return student_data

students = FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=students)

while (True):

    # Present the menu of choices
    IO.output_menu(menu=MENU)

    menu_choice = IO.input_menu_choice()
    # Input user data
    if menu_choice == "1":  # This will not work if it is an integer!
        student = IO.input_student_data(student_data=students)

    # Present the current data
    elif menu_choice == "2":
        IO.output_student_courses(students)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop

print("Program Ended")
