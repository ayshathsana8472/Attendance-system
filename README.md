# 📚 Student Attendance Pro

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-5.2.1-green.svg)
![SQLite](https://img.shields.io/badge/Database-SQLite-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**A modern, elegant desktop application for managing student attendance with a beautiful GUI**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Screenshots](#-screenshots) • [Tech Stack](#-tech-stack)

</div>

---

## ✨ Features

### 🎯 Core Functionality
- **📝 Mark Attendance** - Quick and easy attendance marking with Present/Absent status
- **📊 View Records** - Browse all attendance records in a clean, organized table
- **🗑️ Clear Records** - Safely delete all records with confirmation dialog
- **🔄 Refresh Data** - Instantly update the records view with latest data

### 🎨 User Interface
- **🌓 Dark/Light Mode** - Seamless theme switching for comfortable viewing
- **💎 Modern Design** - Built with CustomTkinter for a premium look and feel
- **📱 Responsive Layout** - Clean sidebar navigation and organized content areas
- **🎨 Color-Coded Status** - Visual indicators (Green for Present, Red for Absent)

### 💾 Data Management
- **🗄️ SQLite Database** - Reliable local storage for all attendance records
- **🔒 Data Persistence** - All records are safely stored and retrievable
- **⚡ Fast Operations** - Optimized database queries for quick performance

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step-by-Step Setup

1. **Clone or Download the Repository**
   ```bash
   git clone <your-repository-url>
   cd Attendance_System
   ```

2. **Create a Virtual Environment** (Recommended)
   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Application**
   ```bash
   python main.py
   ```

---

## 📖 Usage

### 🎓 Marking Attendance

1. Launch the application
2. Navigate to **"Take Attendance"** (default page)
3. Enter the student's name
4. Select status: **Present** or **Absent**
5. Click **"Save Attendance"** button
6. Confirmation message will appear

### 📋 Viewing Records

1. Click **"View Records"** in the sidebar
2. Browse all attendance entries in the table
3. Records display: ID, Name, Date, and Status
4. Use **"Refresh"** to update the view
5. Use **"Clear"** to delete all records (with confirmation)

### 🎨 Changing Appearance

1. Scroll to the bottom of the sidebar
2. Select from **Appearance Mode** dropdown:
   - **Light** - Bright, clean interface
   - **Dark** - Easy on the eyes
   - **System** - Follows your OS theme

---

## 📸 Screenshots

### Main Interface - Take Attendance
```
┌─────────────────────────────────────────────────┐
│  Attendance System  │  Mark Today's Attendance  │
│                     │                           │
│  Take Attendance    │  Date: February 05, 2026  │
│  View Records       │                           │
│                     │  [Enter Student Name]     │
│                     │                           │
│                     │  ○ Present  ○ Absent      │
│  Appearance Mode:   │                           │
│  [System ▼]         │  [Save Attendance]        │
└─────────────────────────────────────────────────┘
```

### View Records Interface
```
┌─────────────────────────────────────────────────┐
│  Attendance System  │  Attendance Records       │
│                     │              [Clear][Refresh]
│  Take Attendance    │                           │
│  View Records       │  ID  Name      Date  Status│
│                     │  ─────────────────────────│
│                     │  1   John Doe  2026-02-05 Present
│                     │  2   Jane Smith 2026-02-05 Absent
│  Appearance Mode:   │  3   Bob Wilson 2026-02-05 Present
│  [System ▼]         │                           │
└─────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.8+** | Core programming language |
| **CustomTkinter** | Modern GUI framework with theming |
| **SQLite3** | Lightweight database for data storage |
| **tkinter.messagebox** | User notifications and confirmations |

---

## 📁 Project Structure

```
Attendance_System/
│
├── main.py              # Application entry point
├── ui.py                # User interface components
├── db.py                # Database operations
├── requirements.txt     # Python dependencies
├── attendance.db        # SQLite database (auto-created)
├── assets/              # Images and resources
└── README.md            # Project documentation
```

---

## 🔧 Key Components

### Database Module (`db.py`)
- `create_table()` - Initialize the attendance database
- `add_attendance()` - Insert new attendance records
- `fetch_attendance()` - Retrieve all records
- `clear_attendance()` - Delete all records

### UI Module (`ui.py`)
- `AttendanceUI` - Main application class
- `show_take_attendance()` - Attendance marking interface
- `show_view_records()` - Records viewing interface
- `save_attendance()` - Handle attendance submission
- `clear_records()` - Handle record deletion with confirmation

---

## 🎯 Features in Detail

### ✅ Safe Record Deletion
When clearing records, the application:
1. Shows a warning confirmation dialog
2. Explains the action is irreversible
3. Only proceeds if user confirms
4. Displays success message
5. Automatically refreshes the view

### 🎨 Professional Design Elements
- **Sidebar Navigation** - Easy access to all features
- **Responsive Buttons** - Hover effects and visual feedback
- **Color Coding** - Intuitive status indicators
- **Clean Typography** - Bold headers and readable fonts
- **Spacing & Layout** - Organized, uncluttered interface

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 Future Enhancements

- [ ] Export records to CSV/Excel
- [ ] Search and filter functionality
- [ ] Student profile management
- [ ] Attendance statistics and reports
- [ ] Date range filtering
- [ ] Individual record editing/deletion
- [ ] Backup and restore functionality
- [ ] Multi-class support

---

## 📄 License

This project is licensed under the MIT License - feel free to use it for personal or educational purposes.

---

## 👨‍💻 Author

**Farzeena**

---

## 🙏 Acknowledgments

- Built with [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) by Tom Schimansky
- Inspired by modern UI/UX design principles
- Created for educational purposes

---

<div align="center">

### ⭐ If you find this project useful, please consider giving it a star!

**Made with ❤️ and Python**

</div>
