import streamlit as st
from utils.style import apply_style

st.set_page_config(page_title="Manage Books", layout="wide")
apply_style()

if 'user' not in st.session_state or not st.session_state['user']:
    st.warning("Please login.")
    st.stop()

if st.session_state['user'].role != 'librarian':
    st.error("Unauthorized.")
    st.stop()

books_manager = st.session_state['books_manager']

st.title("Manage Books")

tab1, tab2 = st.tabs(["Add Book", "Book List"])

with tab1:
    with st.form("add_book"):
        isbn = st.text_input("ISBN")
        title = st.text_input("Title")
        author = st.text_input("Author")
        year = st.text_input("Year")
        publisher = st.text_input("Publisher")
        qty = st.number_input("Quantity", min_value=1, value=3)
        
        if st.form_submit_button("Add Book"):
            from book import Book
            new_book = Book(isbn, title, author, year, publisher, qty)
            books_manager.add_book(new_book)
            st.success("Book added!")

with tab2:
    st.write("Full Catalog")
    all_books = books_manager.list_books()
    for b in all_books:
        with st.expander(f"{b.title} ({b.isbn})"):
            st.write(f"Author: {b.author}")
            st.write(f"Total Qty: {b.total_quantity}")
            st.write(f"Available: {b.available_quantity}")
            if st.button("Delete Book", key=f"del_{b.isbn}"):
                if b.isbn in books_manager.books:
                    del books_manager.books[b.isbn]
                    st.success("Deleted")
                    st.rerun()
