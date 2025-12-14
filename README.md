# Basic Python Calculator 🧮

A beginner-friendly command-line calculator written in **Python**.
This project focuses on using a **dictionary-based switch (switcher)** to allow users to **choose calculation methods dynamically** instead of using long `if-else` statements.

---

## ✨ Features

* User inputs two numbers from the command line
* User selects a calculation method via menu
* Supported operations:

  * Addition (+)
  * Subtraction (-)
  * Multiplication (*)
  * Division (/)
* Clean and readable logic using a **switcher dictionary**

---

## 🧠 Core Concept: Switcher (Dictionary as Switch)

Python does not have a traditional `switch-case` statement (before Python 3.10), so this project uses a **dictionary to simulate switch behavior**.

### How it works:

* Each menu option maps to a function
* The user choice is used as a key
* The corresponding function is executed dynamically

Example concept:

```python
switcher = {
    1: total,
    2: minus,
    3: multiply,
    4: divide
}
```

This approach:

* Avoids long `if-elif-else` chains
* Makes the code easier to extend
* Improves readability and maintainability

---

## 🛠 Technologies Used

* Python 3
* Command Line Interface (CLI)

---

## ▶️ How to Run

```bash
python calculator.py
```

---

## 📌 Example Usage

```
First Number: 10
Second Number: 5

Press 1: Addition (+)
Press 2: Subtraction (-)
Press 3: Multiplication (*)
Press 4: Division (/)

Result of 10 and 5: 15
```

---

## 🚀 Possible Improvements

* Allow repeated calculations in a loop
* Handle invalid inputs more robustly
* Prevent division by zero gracefully
* Refactor into modules
* Use `match-case` (Python 3.10+)

---

## 👨‍💻 Author

**BiOneIsDaBest**
📍 Melbourne, Australia

---

## 🛡️ Copyright

Bản quyền thuộc **BiOneIsDaBest**
📌 Nếu mượn sử dụng hoặc chỉnh sửa, vui lòng **ghi rõ nguồn** hoặc liên hệ qua 
Discord: 👉 [BiOneIsDaBest](https://discord.com/users/1146990393167200276)
Linkedin: 👉 [BiOneIsDaBest](https://www.linkedin.com/in/tung-anh-bao-nguyen-73409b394/)
