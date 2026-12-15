# 🔐 Secure Login System using Python

## 📌 About the Project

I created this project to learn how secure login systems work and how user accounts can be protected.

This is a simple web-based login application developed using Python and Flask. It allows users to register, log in, and log out securely.

## ✨ Features

- User registration and login.
- Password hashing using bcrypt.
- SQLite database to store user details.
- Input validation.
- Protection against SQL injection using parameterized queries.
- Session management.
- Logout functionality.
- CSRF protection for forms.

## 🛠️ Technologies Used

- Python
- Flask
- SQLite
- bcrypt
- Flask-WTF
- HTML and CSS

## 📂 Project Structure

```text
Secure-Login-System/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ▶️ How to Run the Project

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Open the project folder**

```bash
cd Secure-Login-System
```

**Step 3: Install the required packages**

```bash
pip install -r requirements.txt
```

**Step 4: Run the application**

```bash
python app.py
```

**Step 5: Open the website**

Open this address in your browser:

```text
http://127.0.0.1:5000/register
```

Register a new account and then log in.

## 🔒 Security Features

- Passwords are stored as bcrypt hashes instead of plain text.
- Parameterized SQL queries help prevent SQL injection.
- User sessions are used to maintain login status.
- CSRF protection helps secure form submissions.

## 📚 What I Learned

- How to build a simple web application using Flask.
- How user registration and login work.
- How to hash passwords using bcrypt.
- How to connect Python with an SQLite database.
- Basic web security concepts.
- How to manage user sessions.

## 📌 Note

This is a beginner-level educational project. It demonstrates basic login security concepts and is not intended for production use without additional security improvements.

---

**My first Secure Login System project! 🔐**

Thanks for visiting my project. 😊
