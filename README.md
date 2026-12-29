# 🔐 SecurePass Pro – Password Generator

A secure and customizable desktop password generator
built using Python and Tkinter.

Developed as Task 01 of the Python Developer
Internship at Auspify Technologies.

## 📥 Download Application

[![Download SecurePass Pro](https://img.shields.io/badge/Download-SecurePass%20Pro-blue?style=for-the-badge&logo=windows)](https://github.com/vishal-hacks/SecurePass-Pro/releases/latest)

- Version: v1.0.0
- Platform: Windows
- No separate Python installation required.

## ✨ Features

- Secure random password generation
- Custom password length (8–128 characters)
- Generate multiple passwords (1–20)
- Uppercase and lowercase letters
- Numbers and special symbols
- Password strength indicator
- Copy to clipboard
- Show and hide passwords
- Dark and light themes
- Session activity history
- Input validation and error handling
- Windows desktop application
- Custom application icon

## 🛠️ Technologies Used

| Technology  | Purpose                    |
| ----------- | -------------------------- |
| Python      | Application Development    |
| Tkinter     | Graphical User Interface   |
| Secrets     | Secure Password Generation |
| String      | Character Management       |
| Unittest    | Automated Testing          |
| Pillow      | Application Icon Creation  |
| PyInstaller | Windows EXE Packaging      |

## 📂 Project Structure

```text
SecurePass-Pro/
├── main.py
├── gui.py
├── config.py
├── password_generator.py
├── password_strength.py
├── create_icon.py
├── assets/
│   └── icons/
│       ├── securepass.png
│       └── securepass.ico
├── screenshots/
├── tests/
│   └── test_generator.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation

1. Clone or download this repository.

2. Open the project folder.

3. Create a virtual environment.

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows.

```cmd
venv\Scripts\activate.bat
```

5. Run the application.

```bash
python main.py
```

## 📖 How to Use

1. Select the password length.
2. Enter the number of passwords.
3. Select the required character types.
4. Click Generate.
5. Select and copy a generated password.

## 🧪 Automated Testing

Run the unit tests using:

```bash
python -m unittest discover -s tests -v
```

Test Results:

- Total Tests: 11
- Passed: 11
- Failed: 0
- Status: Successful

## 🔒 Security

- Uses Python's secrets module.
- Passwords are generated locally.
- Passwords are not saved to a file.
- Session history stores generation metadata only.
- Password strength is a heuristic estimate.
- Copied passwords may remain in the system clipboard.

## 📦 Windows EXE Build

Install the required build tools:

```bash
python -m pip install pillow pyinstaller
```

Generate the application icon:

```bash
python create_icon.py
```

Build the Windows executable using PyInstaller:

```bash
python -m PyInstaller --noconfirm --clean --onefile --windowed --name SecurePass-Pro --icon "assets/icons/securepass.ico" --add-data "assets/icons/securepass.ico;assets/icons" main.py
```

The generated executable will be available in:

```text
dist/SecurePass-Pro.exe
```

## 📸 Application Screenshots

### 1. Dashboard

![Dashboard](./screenshots/dashboard.png)

### 2. Password Generator

![Password Generator](./screenshots/password-generator.png)

### 3. Custom Password Length

![Custom Password Length](./screenshots/custom-length.png)

### 4. Multiple Password Generation

![Multiple Passwords](./screenshots/multiple-passwords.png)

### 5. Password Strength Checker

![Password Strength](./screenshots/password-strength.png)

### 6. Hidden Passwords

![Hidden Passwords](./screenshots/hidden-passwords.png)

### 7. Session History

![Session History](./screenshots/history.png)

### 8. Clear Passwords

![Clear Passwords](./screenshots/clear-passwords.png)

### 9. Dark Theme

![Dark Mode](./screenshots/dark-mode.png)

### 10. Light Theme

![Light Mode](./screenshots/light-mode.png)

### 11. Automated Unit Testing

![Unit Testing](./screenshots/unit-testing.png)

---

## 🎯 Learning Outcomes

- Python programming
- Object-oriented programming
- GUI development
- Secure random generation
- Exception handling
- Modular programming
- Automated unit testing
- Desktop application packaging

## 👨‍💻 Developer

**Vishal Rakhonde**

Python Developer Intern

## 🏢 Internship Details

- Company: Auspify Technologies
- Domain: Python Development
- Task: 01 – Password Generator
- Project: SecurePass Pro
- Version: 1.0.0

---

⭐ If you find this project useful, consider starring
the repository.

Developed by Vishal Rakhonde.
