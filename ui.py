import customtkinter as ctk
from tkinter import messagebox
from datetime import date
from db import add_attendance, fetch_attendance, clear_attendance

# Configuration
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class AttendanceUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("Student Attendance Pro")
        self.geometry("900x600")
        self.resizable(False, False)

        # Layout Configuration: 2 Columns (Sidebar, Main)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Initialize UI Components
        self.create_sidebar()
        self.create_main_area()
        
        # Show default page
        self.show_take_attendance()

    def create_sidebar(self):
        """Creates the sidebar with navigation buttons."""
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        # App Logo / Title
        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame, 
            text="Attendance\nSystem", 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        # Navigation Buttons
        self.btn_take_attendance = ctk.CTkButton(
            self.sidebar_frame, 
            text="Take Attendance", 
            command=self.show_take_attendance
        )
        self.btn_take_attendance.grid(row=1, column=0, padx=20, pady=10)

        self.btn_view_records = ctk.CTkButton(
            self.sidebar_frame, 
            text="View Records", 
            command=self.show_view_records,
            fg_color="transparent", 
            border_width=2, 
            text_color=("gray10", "#DCE4EE")
        )
        self.btn_view_records.grid(row=2, column=0, padx=20, pady=10)

        # Appearance Mode
        self.appearance_mode_label = ctk.CTkLabel(self.sidebar_frame, text="Appearance Mode:", anchor="w")
        self.appearance_mode_label.grid(row=5, column=0, padx=20, pady=(10, 0))
        self.appearance_mode_optionemenu = ctk.CTkOptionMenu( 
            self.sidebar_frame, 
            values=["Light", "Dark", "System"],
            command=self.change_appearance_mode_event
        )
        self.appearance_mode_optionemenu.grid(row=6, column=0, padx=20, pady=(10, 20))

    def create_main_area(self):
        """Creates the container for main content."""
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

    def change_appearance_mode_event(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)

    # --- Pages ---

    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def update_nav_buttons(self, active_button):
        # Reset styles
        self.btn_take_attendance.configure(fg_color="transparent", border_width=2, text_color=("gray10", "#DCE4EE"))
        self.btn_view_records.configure(fg_color="transparent", border_width=2, text_color=("gray10", "#DCE4EE"))
        
        # Highlight active
        active_button.configure(fg_color=("gray75", "gray25"), text_color=("gray10", "#DCE4EE")) # Slightly different to show active state properly if needed, or use default theme color
        # Actually standard fill is better for active
        active_button.configure(fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"], border_width=0, text_color="white")

    def show_take_attendance(self):
        self.clear_main_frame()
        self.update_nav_buttons(self.btn_take_attendance)

        # Header
        header = ctk.CTkLabel(
            self.main_frame, 
            text="Mark Today's Attendance", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        header.pack(pady=(0, 20), anchor="w")

        # Form Container
        form_frame = ctk.CTkFrame(self.main_frame)
        form_frame.pack(fill="both", expand=True)

        # Date Display
        date_label = ctk.CTkLabel(
            form_frame, 
            text=f"Date: {date.today().strftime('%B %d, %Y')}", 
            font=ctk.CTkFont(size=14)
        )
        date_label.pack(pady=20)

        # Inputs
        self.name_entry = ctk.CTkEntry(form_frame, placeholder_text="Enter Student Name", width=300, height=40)
        self.name_entry.pack(pady=10)

        self.status_var = ctk.StringVar(value="Present")
        radio_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        radio_frame.pack(pady=10)
        
        r1 = ctk.CTkRadioButton(radio_frame, text="Present", variable=self.status_var, value="Present")
        r1.pack(side="left", padx=20)
        r2 = ctk.CTkRadioButton(radio_frame, text="Absent", variable=self.status_var, value="Absent")
        r2.pack(side="left", padx=20)

        # Submit Button
        save_btn = ctk.CTkButton(
            form_frame, 
            text="Save Attendance", 
            width=200, 
            height=40,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.save_attendance
        )
        save_btn.pack(pady=30)

    def show_view_records(self):
        self.clear_main_frame()
        self.update_nav_buttons(self.btn_view_records)

        # Header
        header_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 20))
        
        header = ctk.CTkLabel(
            header_frame, 
            text="Attendance Records", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        header.pack(side="left")

        # Button container
        button_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        button_frame.pack(side="right")
        
        clear_btn = ctk.CTkButton(button_frame, text="Clear", width=80, command=self.clear_records, fg_color="red", hover_color="darkred")
        clear_btn.pack(side="left", padx=(0, 10))
        
        refresh_btn = ctk.CTkButton(button_frame, text="Refresh", width=80, command=self.show_view_records)
        refresh_btn.pack(side="left")

        # Table Header
        table_header = ctk.CTkFrame(self.main_frame, height=40, corner_radius=0)
        table_header.pack(fill="x")
        
        columns = ["ID", "Student Name", "Date", "Status"]
        weights = [1, 3, 2, 2]
        
        for i, col in enumerate(columns):
            lbl = ctk.CTkLabel(table_header, text=col, font=ctk.CTkFont(weight="bold"))
            # Grid doesn't work well with pack, so we use a grid inside the frame
            # Actually easier to use grid for the whole table structure including header
            pass
        
        # NOTE: Re-doing table structure with Grid for alignment
        table_header.destroy()
        
        self.table_frame = ctk.CTkScrollableFrame(self.main_frame, label_text="")
        self.table_frame.pack(fill="both", expand=True)
        self.table_frame.grid_columnconfigure(0, weight=1) # ID
        self.table_frame.grid_columnconfigure(1, weight=3) # Name
        self.table_frame.grid_columnconfigure(2, weight=2) # Date
        self.table_frame.grid_columnconfigure(3, weight=2) # Status

        # Headers
        h_font = ctk.CTkFont(weight="bold")
        ctk.CTkLabel(self.table_frame, text="ID", font=h_font).grid(row=0, column=0, padx=5, pady=5, sticky="w")
        ctk.CTkLabel(self.table_frame, text="Name", font=h_font).grid(row=0, column=1, padx=5, pady=5, sticky="w")
        ctk.CTkLabel(self.table_frame, text="Date", font=h_font).grid(row=0, column=2, padx=5, pady=5, sticky="w")
        ctk.CTkLabel(self.table_frame, text="Status", font=h_font).grid(row=0, column=3, padx=5, pady=5, sticky="w")
        
        # Data
        records = fetch_attendance()
        if not records:
            ctk.CTkLabel(self.table_frame, text="No records found.").grid(row=1, column=0, columnspan=4, pady=20)
            return

        for idx, row_data in enumerate(records, start=1):
            # row_data: (id, name, date, status)
            bg_color = "transparent" # Alternating colors could be added here
            
            ctk.CTkLabel(self.table_frame, text=str(row_data[0])).grid(row=idx, column=0, padx=5, pady=2, sticky="w")
            ctk.CTkLabel(self.table_frame, text=row_data[1]).grid(row=idx, column=1, padx=5, pady=2, sticky="w")
            ctk.CTkLabel(self.table_frame, text=row_data[2]).grid(row=idx, column=2, padx=5, pady=2, sticky="w")
            
            status_color = "green" if row_data[3] == "Present" else "red"
            status_lbl = ctk.CTkLabel(self.table_frame, text=row_data[3], text_color=status_color)
            status_lbl.grid(row=idx, column=3, padx=5, pady=2, sticky="w")
            
            # Separator
            if idx < len(records):
                 separator = ctk.CTkFrame(self.table_frame, height=1, fg_color="gray50")
                 separator.grid(row=idx, column=0, columnspan=4, sticky="ew") # Only works if we adjust row indices, complex. 
                 # Simplified: Just spacing.

    def save_attendance(self):
        name = self.name_entry.get()
        status = self.status_var.get()
        today_str = str(date.today())

        if not name:
            messagebox.showwarning("Missing Input", "Please enter the student's name.")
            return

        add_attendance(name, today_str, status)
        messagebox.showinfo("Success", f"Attendance marked for {name}.")
        self.name_entry.delete(0, "end")

    def clear_records(self):
        """Clear all attendance records after confirmation."""
        result = messagebox.askyesno(
            "Confirm Clear", 
            "Are you sure you want to clear all attendance records?\n\nThis action cannot be undone!",
            icon='warning'
        )
        
        if result:
            clear_attendance()
            messagebox.showinfo("Success", "All attendance records have been cleared.")
            self.show_view_records()  # Refresh the view

if __name__ == "__main__":
    app = AttendanceUI()
    app.mainloop()
 