
# BudgetFlow

BudgetFlow is a full-stack personal finance web application
that helps users manage their monthly income, expenses,
savings, and individual bills.

This project was developed as a Computer Science course
project to demonstrate Python programming, web development,
database management, and version control.

## Features

- Monthly budget calculations
- Custom expense categories
- Real-time expense and savings calculations
- Interactive financial dashboard
- Expense breakdown charts
- Monthly savings percentage
- Budget history
- Individual bill management
- Delete saved budgets and bills
- Input validation and error handling
- Persistent SQLite database storage

## Technologies Used

- Python - Backend logic
- Flask - Web application framework
- HTML - Website structure
- CSS - Website styling
- JavaScript - Interactive functionality
- SQLite - Database management
- Chart.js - Data visualization
- Git and GitHub - Version control

## Installation

1. Download or clone the repository.

2. Open the project folder in VS Code.

3. Create a virtual environment:

       python3 -m venv .venv

4. Activate the virtual environment:

       source .venv/bin/activate

5. Install the required dependencies:

       pip install -r requirements.txt

6. Run the application:

       python app.py

7. Open the application in your browser:

       http://127.0.0.1:5001

The SQLite database is automatically created when
the application starts.

An internet connection is required to load Chart.js.

## Project Structure

    MyApp/
    ├── app.py
    ├── requirements.txt
    ├── README.md
    ├── .gitignore
    ├── static/
    │   ├── style.css
    │   ├── script.js
    │   └── chart.js
    └── templates/
        ├── index.html
        ├── dashboard.html
        ├── history.html
        └── submit_bill.html

## Future Improvements

- Improved responsive design
- Monthly spending comparisons
- Custom savings goals
- Export financial reports

## Author

Adolfo E Reynaga
California State University, Fullerton
