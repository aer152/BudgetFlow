
// Add a new expense
function addExpense() {
    const container = document.getElementById("expense-container");

    const row = document.createElement("div");

    row.className = "expense-row";

    row.innerHTML = `
        <input type="text" name="expense_names"
               placeholder="Expense name" required>

        <input type="number" name="expenses"
               placeholder="Amount" step="0.01" min="0" required>

        <button type="button" class="remove-btn"
                onclick="removeExpense(this)">Remove</button>
    `;

    container.appendChild(row);
}

// Remove an expense
function removeExpense(button) {
    button.parentElement.remove();

    updateBudget();
}

// Update expenses and estimated savings
function updateBudget() {
    const income = Number(
        document.getElementById("income").value
    ) || 0;

    const expenses = document.querySelectorAll(
        'input[name="expenses"]'
    );

    let total = 0;

    expenses.forEach(function(expense) {
        total += Number(expense.value) || 0;
    });

    const savings = income - total;

    document.getElementById("total-expenses").textContent =
        total.toFixed(2);

    document.getElementById("estimated-savings").textContent =
        savings.toFixed(2);
}

// Update whenever the user enters information
document.addEventListener("input", updateBudget);
