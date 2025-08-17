class Expense:
    def __init__(self, amount, category, description=""):
        self.amount = amount
        self.category = category
        self.description = description

    def to_line(self):
        """Convert this expense to a line for file storage"""
        return f"{self.amount},{self.category},{self.description}\n"

class ExpenseManager:
    def __init__(self, filename="expense.txt"):
        self.filename = filename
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
    

import streamlit as st
from PIL import Image

img = Image.open("expense.png")
st.image(img, width=300,clamp=False)

manager = ExpenseManager()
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
