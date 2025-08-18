class Expense:
    def __init__(self, amount, category, description=""):
        self.amount = amount
        self.category = category
        self.description = description

    def to_line(self):
        """Convert this expense to a line for file storage"""
        return f"{self.amount},{self.category},{self.description}\n"


class ExpenseManager:
    def __init__(self, username):
        # Each user gets their own file
        self.filename = f"{username}_expenses.txt"
        self.expenses = self.load_expenses()

    def add_expense(self, expense):
        self.expenses.append(expense)
        with open(self.filename, "a") as f:
            f.write(expense.to_line())

    def load_expenses(self):
        expenses = []
        try:
            with open(self.filename, "r") as f:
                for line in f:
                    parts = line.strip().split(",")
                    if len(parts) == 3:
                        amt, cat, desc = parts
                        expenses.append(Expense(float(amt), cat, desc))
        except FileNotFoundError:
            pass
        return expenses

    def get_total(self):
        return sum(e.amount for e in self.expenses)


# -------------------- Streamlit UI --------------------
import streamlit as st
from PIL import Image

img = Image.open("expense.png")
st.image(img, width=300, clamp=False)

# Ask for username (unique file per user)
username = st.text_input("Enter your name (to save your expenses):")

if username:
    manager = ExpenseManager(username)

    amount = st.number_input("Amount", min_value=0.0)
    category = st.text_input("Category (e.g., Food, Bills)")
    description = st.text_input("Description")

    if st.button("Add Expense"):
        exp = Expense(amount, category, description)
        manager.add_expense(exp)
        st.success("Expense added successfully!")

    if manager.expenses:
        st.subheader("Expenses List:")
        for e in manager.expenses:
            st.write(f"{e.category}: Rs {e.amount} - {e.description}")

        st.subheader("Total Amount Spent:")
        st.write(f"Rs {manager.get_total():.2f}")
else:
    st.warning("Please enter your name to load your personal expense file.")
