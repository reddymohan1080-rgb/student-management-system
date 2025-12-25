# Student Management System

A Python-based **Student Management System** designed using **object-oriented programming (OOP)** principles.
The project demonstrates clean software design, efficient data handling using dictionaries, and persistent storage using JSON.

This system is implemented in a **modular and reproducible manner**, with functionality demonstrated through a Jupyter Notebook.

---

## Features

- Add new student records with unique IDs
- View individual student details
- List all students
- Remove grade calculation based on marks
- Automatic storage using a JSON file
- Persistent storage using a JSON file
- Clean separation of concerns using OOP

---

## Design Highlights

- **Object-Oriented Design**
  - `Student` class encapsulates student-related data and behavior
  - `StudentManager` handles business logic and data persistence
  
- **Efficient Data Structures**
  - Uses Python dictionaries for constant-time lookup by student ID
  
- **Persistent Storage**
  - Student records are stored in a JSON file and loaded automatically
  
- **Notebook-Driven Demonstration**
  -Functionality is demonstrated programmatically using a Jupyter Notebook for easy review and reproducibility

---

## Project Structure
student-management-system/
├── data/
│   └── students.json   # Persistent storage for student records
├── notebooks/
│   └── student_management_system.ipynb   # Notebook demonstrating the system
├── src/
│   ├── manager.py       # StudentManager with CRUD operations
│   └── student.py       # Student class definition
└── README.md

---

## Technologies Used
- Python
- Object-Oriented Programming (OOP)
- Data Structures (Dictionary)
- JSON
- Jupyter Notebook

---

## How to Run
1. Clone the repository:
   ```bash
   git clone <repository-url>
   
2. Navigate to the project directory:
   cd student-management-system

3. Open the notebook:
   jupyter notebook notebooks/student_management_system.ipynb

4. Run all cells sequentially to see the system in action.

## Example Output
{'student_id': 'S002', 'name': 'Meera', 'marks': 92, 'grade': 'A'}

---

## Learning Outcomes
- Applied object-oriented programming in a real-world scenario
- Designed modular and maintainable Python code
- Implemented file-based persistence
- Improved understanding of software system design

---

## Notes
- An optional interactive input cell is included in the notebook to demonstrate user-driven input.
- The primary design emphasizes programmatic execution for clarity and reproducibility.

## License
This project is created for education and learning purposes.