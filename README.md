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



- [ ] Add assignments with name, class and due date

- [ ] Display assignments sorted by due date

- [ ] Remove or mark assignments as finished

- [ ] Save and load assignment data



### Schedule Features



- [ ] Display a warning on startup for assignments due within 2 days



### Version 2.0



- [ ] Implement background deadline notifications

- [ ] Automatically fetch assignments from class websites using Selenium

