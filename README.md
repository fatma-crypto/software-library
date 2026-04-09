# 🏛️ Library Management System

A modern, full-featured Library Management System built with **Python** and **Streamlit**. This application provides a seamless experience for both Library Members and Managers, featuring a user-friendly interface and robust data management.

## 🌟 Features

### 👤 User Portal (Members)
- **Dashboard**: View active loans, reading history summary, and quick stats.
- **Search & Borrow**: 
  - Advanced search (Trie-based) for books by Title, Author, or ISBN.
  - Borrow available books instantly.
- **Reservations**: 
  - Reserve books that are currently out of stock.
  - Automatic queue management (FIFO) for book assignment upon return.
- **History**: View complete borrowing history, return dates, and fines.

### 🛡️ Admin Portal (Manager/Librarian)
- **Dashboard**: Real-time overview of system metrics (Total Books, Members, Active Loans, Overdue Items, Fines).
- **Books Management**: 
  - Add, Update, and Remove books from the catalog.
  - Manage stock quantities.
- **Members Management**: View registered users and manage their accounts.
- **Borrowings Management**: 
  - Track all active loans.
  - Process returns and calculate fines automatically.
- **Reservations Management**: View and manage the reservation queue.
- **Reports & Analytics**: Visualize borrowing trends, popular books, and member activity using interactive charts.

## 🛠️ Tech Stack
- **Frontend**: [Streamlit](https://streamlit.io/)
- **Data Analysis**: [Pandas](https://pandas.pydata.org/)
- **Visualization**: [Altair](https://altair-viz.github.io/)
- **Data Storage**: CSV & JSON (File-based persistence for portability)
- **Algorithms**: Trie Data Structure for efficient search.

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher installed on your system.

### Steps

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```

2. **Install Dependencies**
   It is recommended to use a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   streamlit run app.py
   ```

4. **Access the App**
   Open your web browser and navigate to the URL shown in the terminal (usually `http://localhost:8501`).

## 📁 Project Structure

```
.
├── app.py                  # Main Application Entry Point
├── requirements.txt        # Python dependencies
├── BooksManager.py         # Logic for managing book data (CSV)
├── UserManager.py          # Logic for user authentication and management
├── transaction.py          # Logic for borrowings and returns
├── book.py                 # Book model
├── member.py               # Member model
├── books.csv               # Book catalog data
├── MembersData.csv         # User credentials and data
├── transactions.csv        # Borrowing records
├── ...                     # Other model classes & JSON storage
├── views/                  # UI Components (Pages)
│   ├── dashboard.py        # User Dashboard
│   ├── search.py           # User Search Page
│   ├── admin/              # Admin Portal Views
│   │   ├── dashboard.py
│   │   ├── books.py
│   │   └── ...
│   └── ...
└── utils/                  # Helper utilities (Styling, Data, Trie)
```

## 🔐 Credentials
*Note: This is a demo local application.*
- **Register**: You can register a new account on the login screen.
- **Roles**: 
  - Select "User" for a standard member account.
  - Select "Manager" to create an admin account (Librarian).

---
*Developed for Software Engineering Project.*
