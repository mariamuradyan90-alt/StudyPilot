# StudyPilot

#### Video Demo:  <https://youtu.be/q1dKj8xlaK4?si=ZDKibeDfdcm43t4A>


## Description

StudyPilot is a command-line application built using Python to help students keep track of their assignments for each class.
With the help of a simple menu, StudyPilot allows users to organize their academic responsibilities instead of relying on their memory.
StudyPilot stores assignment information in a CSV file, so when users open the application again, previously saved assignments will still be there.
With StudyPilot, users can add assignments by entering their name, subject and due date. They can view all assignments and see all the important details connected with them, including their name, subject, due date and completion status. Users can also view upcoming and overdue assignments, mark assignments as complete, delete them, and access study statistics, including the total number of assignments, completed assignments, and pending assignments.
StudyPilot was designed to be easy to use with a simple menu.


## Features

- **Add assignments:** Create new assignments by entering their name, subject, and due date.
- **View assignments:** Display all saved assignments along with their details and completion statuses.
- **View deadlines:** Separate unfinished assignments into upcoming and overdue tasks.
- **Complete assignments:** Mark assignments as completed.
- **Delete assignments:** Remove assignments from the tracker.
- **View statistics:** Display the total number of assignments, completed assignments, and pending assignments.


## Technologies Used

- **Python:** Used to develop the program and implement its functionality.
- **CSV:** Used to store assignment information between program sessions.
- **Pytest:** Used to test the program's functions and check that they work correctly.


## Project Files

- `project.py`: Contains the main program and all its functions. It displays the menu and handles the different operations, including adding, viewing, completing, and deleting assignments. It also includes functions for checking deadlines, displaying statistics, and loading and saving assignment data.

- `test_project.py`: Contains pytest tests for the program. It tests whether assignments can be saved and loaded correctly and whether the statistics function calculates the numbers correctly.

- `data/information.csv`: Stores assignment information, including each assignment's name, subject, due date, and completion status. This allows the information to remain saved between program sessions.

- `requirements.txt`: Lists external dependencies required by the project. It is currently empty because the project uses Python's built-in modules and does not require any external packages to run.

## How to Run

1. Make sure Python is installed.
2. Open a terminal in the project directory.
3. Run the following command:

```bash
python project.py
```

4. Select an option from the menu to start managing your assignments.


## How to Run Tests

To run the tests, install pytest if it is not already installed:

```bash
pip install pytest
```

Then execute:

```bash
pytest test_project.py
```


## Design Decisions

I made a numbered menu so the program would be easy to use and user-friendly. I divided the program into different functions, where each one is responsible for a specific task. This design decision makes the code easier to understand and more organized. Most of the functions correspond to the features, although there are two additional ones that are responsible for loading and saving information.
I used dictionaries to represent individual assignments because each assignment contains several pieces of relevant information, including its name, subject, due date, and completion status. I stored these dictionaries in a list so the program could manage multiple assignments together.
I chose to store data in a CSV file because it allows the program to save and retrieve information between sessions. I created separate `load()` and `save()` functions to handle reading from and writing to the CSV file.
I used the `date` class from Python's `datetime` module to check if the entered dates are valid and compare them with today's date to separate assignments into overdue and upcoming tasks. I also included validation to prevent invalid menu selections and empty or incorrect assignment details from being used.
Lastly, I used pytest to test three of my functions, including saving assignments, loading assignments and calculating statistics. The corresponding test functions are called `test_save()`, `test_load()` and `test_stats()`. I chose to test these functions to make sure that the program handles its data correctly.
