# Website Blocker Simulator

A desktop application built using Python, Tkinter, SQLite, and Multithreading that simulates website blocking functionality. The application allows users to manage a list of websites, monitor blocking activities, and simulate website blocking through a user-friendly graphical interface.

## Features

* User Authentication System
* Add Websites to Block List
* Delete Websites from Block List
* SQLite Database Integration
* Activity Logging
* Blocking Scheduler Simulation
* Tkinter-Based GUI
* Multi-threaded Background Process
* Windows Executable Support

## Project Structure

website-blocker-simulator/

├── assets/

│   └── icon.ico

├── data/

│   └── blocker.db

├── database/

│   └── db.py

├── models/

│   └── website.py

├── services/

│   ├── logger.py

│   └── scheduler.py

├── ui/

│   ├── login.py

│   └── dashboard.py

├── main.py

├── requirements.txt

└── README.md

## Technologies Used

* Python 3
* Tkinter
* SQLite3
* Threading
* Git & GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/raj14014/website-blocker-simulator.git
cd website-blocker-simulator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Login Credentials

Username:

```text
admin
```

Password:

```text
admin
```

## Building Executable

Install PyInstaller:

```bash
pip install pyinstaller
```

Generate executable:

```bash
pyinstaller --onefile --windowed main.py
```

Generated file:

```text
dist/main.exe
```

## Future Enhancements

* Real Website Blocking via Hosts File
* User Registration System
* Password Encryption
* Website Categories
* Analytics Dashboard
* Cloud Synchronization
* Dark Mode Interface

## Author

Dhanraj Kumar Sahu

GitHub:
https://github.com/raj14014

## License

This project is developed for educational and learning purposes.
