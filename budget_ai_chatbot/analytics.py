import plotly.express as px


def create_expense_chart(dataframe):
    """
    Generate expense pie chart.
    """

    expenses = dataframe[
        dataframe["transaction_type"] == "Expense"
    ]

    figure = px.pie(
        expenses,
        names="category",
        values="amount",
        title="Expense Breakdown"
    )

    return figure


def calculate_summary(dataframe):
    """
    Calculate financial summary.
    """

    income = dataframe[
        dataframe["transaction_type"] == "Income"
    ]["amount"].sum()

    expenses = dataframe[
        dataframe["transaction_type"] == "Expense"
    ]["amount"].sum()

    balance = income - expenses

    return {
        "income": income,
        "expenses": expenses,
        "balance": balance
    }