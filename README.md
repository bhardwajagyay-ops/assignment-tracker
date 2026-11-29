# assignment-tracker

A Python application to track assignments and deadlines



## The Problem

I often miss my calculus homework as my professor doesn't really follow a schedule while posting homework. This project aims to make sure I don't miss my homework for any of my classes by warning me on startup.

## Tech Stack

- Python: Core programming language.
- datetime: Used for storing dates, sorting assignments
  and calculating upcoming deadlines.
- Pickle: Chosen because it can save and restore Python
  date objects directly without converting them to strings.



## Design





|PART|DECISION|
|-|-|
|Language|Python, command line|
|Fields|name, class, due date |
|MVP actions|add, show sorted by due date, remove or mark finished|
|Saving|data survives closing the program|
|Schedule features|"due soon" warning on startup, for anything within 2 days|





## Roadmap

### MVP (Minimum Viable Product)

- [x] Create an interactive main menu
- [x] Add assignments with hardcoded due dates
- [x] Implement user-entered date parsing
- [x] Display assignments sorted by due date
- [x] Mark assignments as completed and remove
- [x] Save and load assignments using Pickle

### Schedule Features

- [x] Implement startup warnings for assignments due within 2 days on a separate feature branch, test and merge into main

### Error Handling

- [x] Handle invalid dates, empty inputs, invalid menu choices and invalid assignment selections

### Version 2.0

- [ ] Implement background deadline notifications
- [ ] Automatically fetch assignments from class websites using Selenium

## How It Works

The Assignment Tracker is a menu driven Python program that on start up loads in saved assignments and warns the user of upcoming and overdue deadlines. Users can add, view and finish assignments. Input validation is done to avoid invalid entries and selections. Assignments are saved automatically using Pickle when they are added or removed.

![System Diagram](system-diagram.png)

The `assignments.pkl` file is read when the program starts and updated whenever an assignment is added or removed. It is excluded from version control using `.gitignore` because it contains local user data.

## Setup Instructions

### Requirements 

- Python 3.7 or later
- Git

The program does not require any additional Python packages since it only uses the built-in datetime and pickle modules of Python.

### Running The Program

1. Clone the repository:

```bash
git clone https://github.com/bhardwajagyay-ops/assignment-tracker.git
```

2. Navigate to the project folder

```bash
cd assignment-tracker
```

3. Run the program

```bash
python main.py
```

On systems where Python 3 is accessed using 'python3', run:

```bash
python3 main.py
```
When you add the first assignment to the program, a local save file will automatically be created. No existing save file is needed. The program uses Python's built-in datetime and pickle modules, so no other Python packages are needed.

## Example Run

The following example demonstrates adding an assignment, viewing the assignment list, and quitting the program.

```text
$ python main.py

===== Assignment Tracker =====
1. Add assignment
2. View assignments
3. Mark assignment as finished
4. Quit
Enter your choice: 1
Enter assignment name: Homework 1
Enter class name: CS18000
Enter due date (YYYY-MM-DD): 2026-12-05
Assignment added successfully!

===== Assignment Tracker =====
1. Add assignment
2. View assignments
3. Mark assignment as finished
4. Quit
Enter your choice: 2

===== Assignments =====
1. Homework 1 | CS18000 | Due: 2026-12-05

===== Assignment Tracker =====
1. Add assignment
2. View assignments
3. Mark assignment as finished
4. Quit
Enter your choice: 4
Goodbye!
```

The assignment is automatically saved to `assignments.pkl` and will remain available the next time the program is launched.

## Demo

## Demo

[Watch the video walkthrough](https://www.youtube.com/watch?v=7Td3SN2secs)
