
from flask import Flask, render_template, request, redirect
import sqlite3
import os
import math
from datetime import datetime

app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(__file__), "budget.db")


# Initialize the database
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create budgets table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            income REAL,
            total_expenses REAL,
            savings REAL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create bills table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            amount REAL,
            category TEXT,
            payment_date TEXT
        )
    """)

    conn.commit()
    conn.close()



# Save budget information to the database
def save_budget(budget):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO budgets (income, total_expenses, savings)
        VALUES (?, ?, ?)
    """, (
        budget["Income"],
        budget["Total Expenses"],
        budget["Savings"]
    ))

    conn.commit()
    conn.close()


# Save individual bills to the database
def save_bill(name, amount, category, payment_date):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO bills (name, amount, category, payment_date)
        VALUES (?, ?, ?, ?)
    """, (name, amount, category, payment_date))

    conn.commit()
    conn.close()


# Create a function to calculate the monthly budget
def calculate_monthly_budget(income, expenses):
    total_expenses = sum(expenses)
    savings = income - total_expenses

    budget = {
        "Income": income,
        "Total Expenses": total_expenses,
        "Savings": savings
    }

    return budget

#homepage
@app.route("/")
def home():
    return render_template("index.html")

#calc and display the budget 


@app.route("/dashboard", methods=["POST"])
def dashboard():

    try:
        income = float(request.form["income"])

        if not math.isfinite(income) or income < 0:
            return render_template(
                "index.html",
                error="Please enter a valid, non-negative income."
            )

        expense_names = request.form.getlist("expense_names")

        expenses = []

        for amount in request.form.getlist("expenses"):
            amount = float(amount)

            if not math.isfinite(amount) or amount < 0:
                return render_template(
                    "index.html",
                    error="Please enter valid, non-negative expenses."
                )

            expenses.append(amount)

        if len(expense_names) != len(expenses):
            return render_template(
                "index.html",
                error="Every expense must have a name and amount."
            )

        for name in expense_names:
            if not name.strip():
                return render_template(
                    "index.html",
                    error="Expense names cannot be empty."
                )

        expense_details = list(zip(expense_names, expenses))

        budget = calculate_monthly_budget(income, expenses)

        if income > 0:
            savings_rate = (budget["Savings"] / income) * 100
        else:
            savings_rate = 0

        save_budget(budget)

        return render_template(
            "dashboard.html",
            budget=budget,
            expense_details=expense_details,
            savings_rate=savings_rate
        )

    except (ValueError, KeyError):
        return render_template(
            "index.html",
            error="Please enter valid financial information."
        )


# Retrieve previously saved budgets
@app.route("/history")
def history():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM budgets
        ORDER BY id DESC
    """)

    budgets = cursor.fetchall()

    conn.close()

    return render_template("history.html", budgets=budgets)


#
# Submit and display individual bills
@app.route("/submit_bill", methods=["GET", "POST"])
def submit_bill():

    error = None

    if request.method == "POST":

        try:
            name = request.form["name"].strip()
            amount = float(request.form["amount"])
            category = request.form["category"]
            payment_date = request.form["payment_date"]

            if not name:
                error = "Bill name cannot be empty."

            elif not math.isfinite(amount) or amount <= 0:
                error = "Please enter a valid bill amount."

            elif category not in [
                "Housing", "Utilities", "Transportation",
                "Groceries", "Entertainment",
                "Subscriptions", "Other"
            ]:
                error = "Please select a valid category."

            elif not payment_date:
                error = "Please select a payment date."

            else:
                datetime.strptime(payment_date, "%Y-%m-%d")

                save_bill(name, amount, category, payment_date)

                return redirect("/submit_bill")

        except (ValueError, KeyError):
            error = "Please enter valid bill information."

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM bills
        ORDER BY id DESC
    """)

    bills = cursor.fetchall()

    conn.close()

    total_bills = sum(bill[2] for bill in bills)

    return render_template(
        "submit_bill.html",
        bills=bills,
        total_bills=total_bills,
        error=error
    )


# Delete an individual bill
@app.route("/delete_bill/<int:bill_id>", methods=["POST"])
def delete_bill(bill_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM bills
        WHERE id = ?
    """, (bill_id,))

    conn.commit()
    conn.close()

    return redirect("/submit_bill")


# Delete a saved budget
@app.route("/delete_budget/<int:budget_id>", methods=["POST"])
def delete_budget(budget_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM budgets
        WHERE id = ?
    """, (budget_id,))

    conn.commit()
    conn.close()

    return redirect("/history")

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5001)




