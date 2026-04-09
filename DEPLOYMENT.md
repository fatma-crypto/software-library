# 🚀 Deployment Guide: Streamlit Cloud

This guide will walk you through deploying your Library Management System to Streamlit Cloud.

## 📋 Prerequisites

1.  **GitHub Account**: You need a [GitHub account](https://github.com/).
2.  **Streamlit Cloud Account**: Sign up at [share.streamlit.io](https://share.streamlit.io/) (you can sign in with GitHub).

## ✅ Step 1: Verify Project Files

Ensure the following files are in your project root (I have already checked/created these):
- `app.py`: The main application file.
- `requirements.txt`: List of dependencies (`streamlit`, `pandas`, `altair`).
- Data files: `books.csv`, `MembersData.csv`, etc.

## 📤 Step 2: Push to GitHub

You need to push your local code to a public (or private) GitHub repository.

1.  **Create a new Repository** on GitHub (e.g., `library-system`).
2.  **Push your code**:
    Open your terminal in the project folder and run:
    ```bash
    git init  # If not already initialized
    git add .
    git commit -m "Initial commit for deployment"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/library-system.git
    git push -u origin main
    ```
    *(Replace `YOUR_USERNAME` and `library-system` with your details)*

## ☁️ Step 3: Deploy on Streamlit Cloud

1.  Go to [share.streamlit.io](https://share.streamlit.io/).
2.  Click **"New app"**.
3.  **Authorize Streamlit** to access your GitHub repositories (if asked).
4.  **Select Repository**: Choose the `library-system` repo you just created.
5.  **Branch**: `main`.
6.  **Main file path**: `app.py`.
7.  Click **"Deploy!"**.

## ⚠️ Important Note on Data Persistence

Since this application uses **local CSV and JSON files** for storage (`books.csv`, `history.json`, etc.):

*   **Data Reset on Restart**: When Streamlit Cloud updates or restarts your app (which happens frequently), any *new* books or members added *during* the live session **will be lost** or reset to the state of the files in your GitHub repository.
*   **Recommendation**: For a production app where users need to save data permanently, you should connect a database (like Google Sheets, AWS S3, or Supabase) instead of using local files.

## 🎨 Troubleshooting

- **Image not loading?** Ensure `library_bg.jpg` was pushed to GitHub.
- **App crashing?** Check the "Manage app" logs on Streamlit Cloud for error details.
