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
|Fields|name, class, due date (11:59 pm assumed)|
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

- [ ] Handle invalid dates, empty inputs and invalid menu choices

### Version 2.0

- [ ] Implement background deadline notifications
- [ ] Automatically fetch assignments from class websites using Selenium

