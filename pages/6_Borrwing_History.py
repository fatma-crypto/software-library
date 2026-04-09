import streamlit as st
from utils.style import apply_style
from utils.data_manager import DataManager
from datetime import datetime

st.set_page_config(page_title="Borrowing History", layout="wide")
apply_style()

if 'user' not in st.session_state or not st.session_state['user']:
    st.warning("Please login.")
    st.stop()

user = st.session_state['user']
books_manager = st.session_state['books_manager']

st.title("Borrowing History")

# Active Loans
st.subheader("Active Loans")
loans = DataManager.get_user_loans(user.email)
if loans:
    for loan in loans:
        book = books_manager.get_book(loan['isbn'])
        title = book.title if book else "Unknown Book"
        st.info(f" **{title}** - Due: {loan['due_date']}")
        # Return button moved here or keep only in specific place? 
        # Requirement said "My Books" page. This allows return here too for convenience.
        if st.button("Return Book", key=f"ret_hist_{loan['isbn']}"):
            msg = user.return_book(book)
            DataManager.remove_loan(user.email, loan['isbn'])
            st.success(msg)
            st.rerun()
else:
    st.write("No books currently borrowed.")

st.divider()

# Past History
st.subheader("Returned Books")
history = user.get_history()
if history:
    for record in history:
        with st.expander(f"{record['title']} (Returned: {record['return_date']})"):
            st.write(f"Author: {record['author']}")
            if record['fine'] > 0:
                st.error(f"Fine Paid: {record['fine']} LE")
            else:
                st.success("Returned on time.")
else:
    st.write("No history records.")
