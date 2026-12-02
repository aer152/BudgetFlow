
// Retrieve expense data from HTML
const expenseData = JSON.parse(
    document.getElementById("expense-data").textContent
);


// Retrieve expense names and amounts
const expenseNames = expenseData.map(expense => expense[0]);
const expenseAmounts = expenseData.map(expense => expense[1]);

// Locate the chart element
const ctx = document.getElementById("expenseChart");

// Create the expense chart
new Chart(ctx, {
    type: "doughnut",

    data: {
        labels: expenseNames,

        datasets: [{
            label: "Monthly Expenses",
            data: expenseAmounts,

            backgroundColor: [
                "#15803d",
                "#3b82f6",
                "#f59e0b",
                "#8b5cf6",
                "#dc2626",
                "#06b6d4",
                "#ec4899"
            ],

            borderWidth: 2,
            borderColor: "#ffffff"
        }]
    },

    options: {
        responsive: true,

        plugins: {
            legend: {
                position: "bottom"
            },

            tooltip: {
                callbacks: {
                    label: function(context) {
                        return context.label + ": $" +
                            context.raw.toFixed(2);
                    }
                }
            }
        }
    }
});
