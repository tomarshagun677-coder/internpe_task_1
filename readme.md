# 🕐 Python Digital Clock

A simple and modern **Digital Clock GUI application** built using **Python and Tkinter**. The application displays the current time and date in real-time and automatically updates every second.

## ✨ Features

* 🕐 Displays real-time hours, minutes, and seconds
* 🌓 Shows AM/PM format
* 📅 Displays current day, date, month, and year
* 🔄 Automatically updates every second
* 🟢 Live status indicator
* 🖥️ User-friendly graphical interface
* 🎨 Modern dark-themed interface
* ⚡ Lightweight and easy to run

## 🛠️ Technologies Used

* **Python 3**
* **Tkinter** – For GUI development
* **Datetime** – For retrieving the current date and time

## 📂 Project Structure

```text id="b6x4p8"
Digital-Clock/
│
├── digital_clock.py
└── README.md
```

## 🚀 How to Run

### 1. Clone the Repository

```bash id="x0m2kq"
git clone https://github.com/your-username/digital-clock.git
```

### 2. Open the Project Folder

```bash id="9g3y1r"
cd digital-clock
```

### 3. Run the Application

```bash id="d6k9q2"
python digital_clock.py
```

The Digital Clock GUI will open on your screen.

## 🖥️ How It Works

The application uses Python's `datetime` module to get the current date and time.

The `after()` method of Tkinter is used to update the clock every **1000 milliseconds (1 second)**.

```python
root.after(1000, update_clock)
```

The time is formatted using:

```python
current_time.strftime("%I:%M:%S %p")
```

The date is formatted using:

```python
current_time.strftime("%A, %d %B %Y")
```

## 📸 Screenshot

Add your project screenshot here:

```markdown
![Python Digital Clock](screenshot.png)
```

## 📚 Learning Outcomes

Through this project, I learned and practiced:

* Python GUI development
* Tkinter widgets
* `Label` widget
* `Frame` widget
* GUI layout using `pack()`
* Python `datetime` module
* Date and time formatting
* Real-time GUI updates
* Tkinter `after()` method
* Basic GUI styling

## 🔮 Future Improvements

The project can be enhanced by adding:

* ⏰ Alarm functionality
* ⏱️ Stopwatch
* ⏳ Countdown timer
* 🌙 Light/Dark mode
* 🌍 Multiple time zones
* 🎨 Custom themes
* 🔔 Alarm sound notifications

## 👩‍💻 Author

**Shagun Tomar**

## ⭐ Acknowledgement

This project was created as part of my Python GUI development and internship task practice.

---

⭐ **If you like this project, consider giving the repository a star!**
