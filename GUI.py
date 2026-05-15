import tkinter as tk
from tkinter import ttk, messagebox
import crud
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from collections import Counter
import csv
import os
from datetime import datetime

# ---------------------------
# App Setup
# ---------------------------
root = tk.Tk()
root.title("Task & Skills Manager")
root.geometry("900x540")
root.configure(bg="#eef4ff")

# ---------------------------
# Top Dashboard (Cards)
# ---------------------------
top_frame = tk.Frame(root, bg="#eef4ff")
top_frame.pack(fill=tk.X, padx=10, pady=10)

card_total = tk.Label(top_frame, text="Total: 0", bg="#4a7cff", fg="white", width=20, font=("Segoe UI", 10, "bold"))
card_total.pack(side=tk.LEFT, padx=5)

card_completed = tk.Label(top_frame, text="Completed: 0", bg="#2ecc71", fg="white", width=20, font=("Segoe UI", 10, "bold"))
card_completed.pack(side=tk.LEFT, padx=5)

card_pending = tk.Label(top_frame, text="Pending: 0", bg="#e67e22", fg="white", width=20, font=("Segoe UI", 10, "bold"))
card_pending.pack(side=tk.LEFT, padx=5)

# ---------------------------
# Styling
# ---------------------------
style = ttk.Style(root)
style.theme_use("clam")

style.configure(
    "Treeview",
    background="#ffffff",
    foreground="#222222",
    rowheight=28,
    fieldbackground="#f7f9ff",
    font=("Segoe UI", 10)
)

style.configure(
    "Treeview.Heading",
    background="#4a7cff",
    foreground="#ffffff",
    font=("Segoe UI", 11, "bold")
)

style.map(
    "Treeview",
    background=[('selected', '#a2c4ff')],
    foreground=[('selected', '#000000')]
)

# ---------------------------
# Frames
# ---------------------------
header_frame = tk.Frame(root, bg="#4a7cff", pady=12)
header_frame.pack(fill=tk.X)

content_frame = tk.Frame(root, bg="#eef4ff")
content_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)

left_frame = tk.Frame(content_frame, bg="#dce8ff")
left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))

right_frame = tk.Frame(content_frame, bg="#eef4ff")
right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

bottom_frame = tk.Frame(root, bg="#eef4ff", pady=10)
bottom_frame.pack(side=tk.BOTTOM, fill=tk.X)

# ---------------------------
# Header
# ---------------------------
header_label = tk.Label(
    header_frame,
    text="Welcome to your Task & Skills Manager",
    font=("Segoe UI", 18, "bold"),
    bg="#4a7cff",
    fg="#ffffff"
)
header_label.pack()

subtitle_label = tk.Label(
    header_frame,
    text="Organize your people, skills and tasks with a friendly dashboard.",
    font=("Segoe UI", 10),
    bg="#4a7cff",
    fg="#eef4ff"
)
subtitle_label.pack()

# ---------------------------
# Enhanced Message Area
# ---------------------------
message_frame = tk.Frame(bottom_frame, bg="#eef4ff", relief="groove", bd=2)
message_frame.pack(side=tk.LEFT, padx=20, fill=tk.X, expand=True)

message_label = tk.Label(
    message_frame,
    text="🎯 Ready to manage your tasks! Add a user to get started.",
    font=("Segoe UI", 10, "bold"),
    bg="#eef4ff",
    fg="#2d3b6f",
    wraplength=600,
    justify="left",
    padx=10,
    pady=5
)
message_label.pack(fill=tk.X)

# ---------------------------
# Helper Functions
# ---------------------------
def create_field(parent, text):
    label = tk.Label(
        parent,
        text=text,
        font=("Segoe UI", 10, "bold"),
        bg="#dce8ff",
        fg="#2d3b6f"
    )
    label.pack(anchor="w", pady=(12, 4), padx=10)
    return label

def show_message(message, color="#2d3b6f"):
    message_label.config(text=message, fg=color)

def clear_form():
    name_entry.delete(0, tk.END)
    skills_entry.delete(0, tk.END)
    task_entry.delete(0, tk.END)
    status_combo.current(0)

# ---------------------------
# Enhanced Button Styling
# ---------------------------
def create_styled_button(parent, text, bg_color, fg_color="#ffffff", command=None, width=12, font_size=10):
    """Create a modern styled button with hover effects"""
    button = tk.Button(
        parent,
        text=text,
        bg=bg_color,
        fg=fg_color,
        font=("Segoe UI", font_size, "bold"),
        width=width,
        bd=0,
        relief="flat",
        padx=10,
        pady=5,
        cursor="hand2",
        command=command
    )

    # Add hover effect
    def on_enter(e):
        button.config(bg=lighten_color(bg_color, 0.2))

    def on_leave(e):
        button.config(bg=bg_color)

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)

    return button

def lighten_color(color, factor=0.2):
    """Lighten a hex color by a factor"""
    if color.startswith('#'):
        r = int(color[1:3], 16)
        g = int(color[3:5], 16)
        b = int(color[5:7], 16)

        r = min(255, int(r + (255 - r) * factor))
        g = min(255, int(g + (255 - g) * factor))
        b = min(255, int(b + (255 - b) * factor))

        return f"#{r:02x}{g:02x}{b:02x}"
    return color

# ---------------------------
# Enhanced Form Styling
# ---------------------------
def create_styled_entry(parent, width=30):
    """Create a modern styled entry field"""
    entry = tk.Entry(
        parent,
        font=("Segoe UI", 10),
        width=width,
        bd=0,
        relief="flat",
        bg="#ffffff",
        fg="#2d3b6f"
    )
    # Add subtle border effect
    entry.config(highlightbackground="#a2c4ff", highlightcolor="#4a7cff", highlightthickness=1)
    return entry

def create_styled_label(parent, text, icon=""):
    """Create a modern styled label with optional icon"""
    label = tk.Label(
        parent,
        text=f"{icon} {text}",
        font=("Segoe UI", 10, "bold"),
        bg="#dce8ff",
        fg="#2d3b6f"
    )
    return label

# ---------------------------
# Enhanced Form (Left Panel)
# ---------------------------
# Add instructions panel
instructions_frame = tk.Frame(left_frame, bg="#fef3cd", relief="groove", bd=1)
instructions_frame.pack(fill=tk.X, padx=10, pady=(12, 8))

instructions_label = tk.Label(
    instructions_frame,
    text="📌 HOW TO USE:\n➕ Add: Fill all fields → Click Add User\n✏️ Update: Select user → Edit name/skills/task → Click Update\n🗑️ Delete: Select user → Click Delete",
    font=("Segoe UI", 8),
    bg="#fef3cd",
    fg="#856404",
    justify="left",
    padx=8,
    pady=6
)
instructions_label.pack()

create_styled_label(left_frame, "Name", "👤").pack(anchor="w", pady=(12, 4), padx=10)
name_entry = create_styled_entry(left_frame, 30)
name_entry.pack(padx=10, ipady=6)

create_styled_label(left_frame, "Skills", "🎯").pack(anchor="w", pady=(12, 4), padx=10)
skills_entry = create_styled_entry(left_frame, 30)
skills_entry.pack(padx=10, ipady=6)

create_styled_label(left_frame, "Task", "📋").pack(anchor="w", pady=(12, 4), padx=10)
task_entry = create_styled_entry(left_frame, 30)
task_entry.pack(padx=10, ipady=6)

create_styled_label(left_frame, "Status", "🔄").pack(anchor="w", pady=(12, 4), padx=10)
status_combo = ttk.Combobox(
    left_frame,
    values=["Pending", "In Progress", "Completed"],
    font=("Segoe UI", 10),
    state="readonly",
    width=28
)
status_combo.pack(padx=10, ipady=6)
status_combo.current(0)

# ---------------------------
# Modern Styled Buttons
# ---------------------------
button_frame = tk.Frame(left_frame, bg="#dce8ff")
button_frame.pack(pady=20)

# Main CRUD buttons with modern styling
add_button = create_styled_button(
    button_frame, "➕ Add User", "#4CAF50", "#ffffff", width=14, font_size=10
)
add_button.grid(row=0, column=0, padx=3, pady=3)

update_button = create_styled_button(
    button_frame, "✏️ Update User", "#2196F3", "#ffffff", width=14, font_size=10
)
update_button.grid(row=0, column=1, padx=3, pady=3)

add_task_button = create_styled_button(
    button_frame, "📋 Add Task", "#00BCD4", "#ffffff", width=14, font_size=10
)
add_task_button.grid(row=0, column=2, padx=3, pady=3)

update_status_button = create_styled_button(
    button_frame, "🔄 Update Status", "#FF5722", "#ffffff", width=14, font_size=10
)
update_status_button.grid(row=1, column=0, padx=3, pady=3)

agg_report_button = create_styled_button(
    button_frame, "📈 Analytics Report", "#795548", "#ffffff", width=14, font_size=10
)
agg_report_button.grid(row=1, column=1, padx=3, pady=3)

csv_report_button = create_styled_button(
    button_frame, "📊 Export CSV", "#607D8B", "#ffffff", width=14, font_size=10
)
csv_report_button.grid(row=1, column=2, padx=3, pady=3)

clear_button = create_styled_button(
    button_frame, "🧹 Clear Form", "#9E9E9E", "#ffffff", width=14, font_size=10, command=clear_form
)
clear_button.grid(row=2, column=1, padx=3, pady=3)

delete_button = create_styled_button(
    button_frame, "🗑️ Delete User", "#F44336", "#ffffff", width=14, font_size=10
)
delete_button.grid(row=2, column=0, padx=3, pady=3)

# Array operation buttons with attractive colors
array_frame = tk.Frame(left_frame, bg="#dce8ff")
array_frame.pack(pady=(0, 20))

add_skill_button = create_styled_button(
    array_frame, "🎯 Add Skill", "#FF9800", "#ffffff", width=14, font_size=9
)
add_skill_button.grid(row=0, column=0, padx=3, pady=3)

remove_skill_button = create_styled_button(
    array_frame, "❌ Remove Skill", "#9C27B0", "#ffffff", width=14, font_size=9
)
remove_skill_button.grid(row=0, column=1, padx=3, pady=3)

# ---------------------------
# Table (Right Panel)
# ---------------------------
columns = ("Name", "Skills", "Task", "Status")

tree = ttk.Treeview(
    right_frame,
    columns=columns,
    show="headings",
    selectmode="browse"
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=150)

tree.pack(fill=tk.BOTH, expand=False)

scrollbar = ttk.Scrollbar(
    right_frame,
    orient=tk.VERTICAL,
    command=tree.yview
)
tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# ---------------------------
# Charts
# ---------------------------
chart_frame = tk.Frame(right_frame, height=300, bg="#eef4ff")
chart_frame.pack(fill=tk.X, expand=False, pady=(10, 0))

notebook = ttk.Notebook(chart_frame)
notebook.pack(fill=tk.BOTH, expand=True)

bar_tab = tk.Frame(notebook, bg="#ffffff")
pie_tab = tk.Frame(notebook, bg="#ffffff")
line_tab = tk.Frame(notebook, bg="#ffffff")

notebook.add(bar_tab, text="Bar Chart")
notebook.add(pie_tab, text="Pie Chart")
notebook.add(line_tab, text="Line Chart")

def draw_charts():
    # Bar Chart
    for widget in bar_tab.winfo_children():
        widget.destroy()
    data = {}
    results = crud.get_status_report()
    for r in results:
        data[r["_id"]] = r["count"]
    if data:
        fig, ax = plt.subplots(figsize=(4, 3))
        ax.bar(data.keys(), data.values(), color=['#4a7cff', '#2ecc71', '#e67e22'])
        ax.set_title("Tasks by Status")
        ax.set_ylabel("Count")
        canvas = FigureCanvasTkAgg(fig, master=bar_tab)
        canvas.draw()
        canvas.get_tk_widget().pack()

    # Pie Chart
    for widget in pie_tab.winfo_children():
        widget.destroy()
    all_skills = []
    for doc in crud.get_tasks():
        all_skills.extend(doc.get("skills", []))
    if all_skills:
        from collections import Counter
        data = Counter(all_skills)
        fig, ax = plt.subplots(figsize=(4, 3))
        ax.pie(data.values(), labels=data.keys(), autopct="%1.1f%%")
        ax.set_title("Skills Distribution")
        canvas = FigureCanvasTkAgg(fig, master=pie_tab)
        canvas.draw()
        canvas.get_tk_widget().pack()

    # Line Chart (Tasks per User)
    for widget in line_tab.winfo_children():
        widget.destroy()
    users = crud.get_tasks_per_user()
    if users:
        names = [str(u.get("name", u.get("_id", ""))) for u in users]
        counts = [int(u.get("total_tasks", 0)) for u in users]
        fig, ax = plt.subplots(figsize=(4, 3))
        ax.plot(names, counts, marker='o', color='#4a7cff')
        ax.set_title("Tasks per User")
        ax.set_ylabel("Task Count")
        ax.tick_params(axis='x', rotation=45)
        canvas = FigureCanvasTkAgg(fig, master=line_tab)
        canvas.draw()
        canvas.get_tk_widget().pack()

# ---------------------------
# Recent Activities Section
# ---------------------------
activities_frame = tk.Frame(right_frame, bg="#eef4ff", relief="groove", bd=2)
activities_frame.pack(fill=tk.X, pady=(10, 0))

activities_label = tk.Label(
    activities_frame,
    text="📋 Recent Activities",
    font=("Segoe UI", 12, "bold"),
    bg="#eef4ff",
    fg="#2d3b6f"
)
activities_label.pack(pady=(10, 5))

activities_listbox = tk.Listbox(
    activities_frame,
    height=8,
    font=("Segoe UI", 9),
    bg="#ffffff",
    fg="#2d3b6f",
    selectbackground="#a2c4ff",
    relief="flat",
    bd=1
)
activities_listbox.pack(fill=tk.X, padx=10, pady=(0, 10))

def refresh_activities():
    """Refresh the activities list"""
    activities_listbox.delete(0, tk.END)
    try:
        activities = crud.get_recent_activities(8)  # Show last 8 activities
        for activity in activities:
            timestamp = activity.get("timestamp", datetime.now())
            if isinstance(timestamp, datetime):
                time_str = timestamp.strftime("%H:%M:%S")
            else:
                time_str = "Unknown"

            activity_type = activity.get("type", "UNKNOWN")
            user = activity.get("user", "Unknown")
            details = activity.get("details", "")

            # Format activity display
            display_text = f"[{time_str}] {activity_type}: {user}"
            if details:
                display_text += f" - {details}"

            activities_listbox.insert(tk.END, display_text)
    except Exception as e:
        activities_listbox.insert(tk.END, f"Error loading activities: {str(e)}")

# ---------------------------
# Data Logic
# ---------------------------
current_selected_user = None  # Track which user is currently selected

def on_tree_select(event):
    """Populate form fields when a user is selected in the table"""
    global current_selected_user
    selected = tree.selection()
    if selected:
        user_name = find_user_from_selection(selected[0])
        if user_name:
            current_selected_user = user_name
            # Find the user in the database and populate the form
            for doc in crud.get_tasks():
                if doc.get("name") == user_name:
                    # Only populate fields that have data - leave empty fields empty
                    # so they don't overwrite existing data when updating
                    name_entry.delete(0, tk.END)
                    name_entry.insert(0, user_name)

                    skills_list = doc.get("skills", [])
                    if skills_list:  # Only populate if there are skills
                        skills_entry.delete(0, tk.END)
                        skills_entry.insert(0, ", ".join(skills_list))

                    # Don't populate task field - user should enter new tasks manually
                    # Don't change status combo - user should select status for new tasks

                    show_message(f"📌 Selected user: {user_name} - Edit fields and click Update", "#4a7cff")
                    break

# Bind tree selection event to populate form
tree.bind("<<TreeviewSelect>>", on_tree_select)

def refresh_table():
    global current_selected_user
    tree.delete(*tree.get_children())
    current_selected_user = None
    for doc in crud.get_tasks():
        skills_str = ", ".join(doc.get("skills", []))
        tasks = doc.get("tasks", [])

        if tasks:
            # Show each task as a separate row with user info
            for i, task in enumerate(tasks):
                task_title = task.get("title", "")
                task_status = task.get("status", "")
                user_name = doc.get("name", "")
                if i == 0:
                    # First task shows user name and skills
                    tree.insert(
                        "", tk.END,
                        values=(user_name, skills_str, task_title, task_status)
                    )
                else:
                    # Subsequent tasks show empty user name and skills to group them
                    tree.insert(
                        "", tk.END,
                        values=("", "", task_title, task_status)
                    )
        else:
            # No tasks, just show user info
            tree.insert(
                "", tk.END,
                values=(doc.get("name", ""), skills_str, "", "")
            )

    update_summary()
    refresh_activities()  # Also refresh activities

def update_summary():
    total = 0
    completed = 0
    pending = 0
    for doc in crud.get_tasks():
        if isinstance(doc.get("tasks"), list):
            for t in doc["tasks"]:
                total += 1
                if t.get("status") == "Completed":
                    completed += 1
                elif t.get("status") == "Pending":
                    pending += 1
    card_total.config(text=f"Total: {total}")
    card_completed.config(text=f"Completed: {completed}")
    card_pending.config(text=f"Pending: {pending}")

    draw_charts()

def add_task():
    name = name_entry.get().strip()
    skills = skills_entry.get().strip()
    task = task_entry.get().strip()
    status = status_combo.get()

    if not name or not skills or not task:
        messagebox.showwarning("Input Required", "⚠️ Please fill in all fields: Name, Skills, and Task!")
        show_message("⚠️ Please fill in all fields: Name, Skills, and Task!", "#b02a2a")
        return

    try:
        crud.add_task({
            "name": name,
            "skills": [s.strip() for s in skills.split(",") if s.strip()],  # Clean up skills
            "tasks": [{"title": task, "status": status}]
        })

        refresh_table()
        success_msg = f"✅ User '{name}' added successfully with task '{task}'!"
        messagebox.showinfo("Success", success_msg)
        show_message(success_msg, "#1a6e1a")
        clear_form()
    except Exception as e:
        error_msg = f"❌ Error adding user: {str(e)}"
        messagebox.showerror("Error", error_msg)
        show_message(error_msg, "#b02a2a")

def find_user_from_selection(selected_item):
    """Find the user name from a selected tree item, even if it's a sub-task row"""
    user_name = tree.item(selected_item, "values")[0]
    print(f"DEBUG: Selected item has user_name: '{user_name}'")
    
    # If user name is empty, it means we selected a sub-task row
    # We need to find the parent user by searching backwards
    if not user_name:
        print(f"DEBUG: User name is empty, searching for parent user...")
        all_items = tree.get_children()
        selected_index = all_items.index(selected_item) if selected_item in all_items else -1
        print(f"DEBUG: Selected index: {selected_index} out of {len(all_items)} items")
        
        # Search backwards to find the row with the user name
        for i in range(selected_index - 1, -1, -1):
            potential_user = tree.item(all_items[i], "values")[0]
            if potential_user:  # Found a user name
                print(f"DEBUG: Found parent user: '{potential_user}'")
                return potential_user
        print(f"DEBUG: No parent user found in search")
    
    print(f"DEBUG: Returning user_name: '{user_name}'")
    return user_name

def update_task():
    global current_selected_user
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Selection Required", "⚠️ Please select a user from the table to update!")
        show_message("⚠️ Please select a user from the table to update!", "#b02a2a")
        return

    old_user_name = find_user_from_selection(selected[0])
    new_name = name_entry.get().strip()
    skills = skills_entry.get().strip()
    task = task_entry.get().strip()
    status = status_combo.get()

    if not old_user_name:
        messagebox.showerror("Error", "❌ No user selected for update!")
        show_message("❌ No user selected for update!", "#b02a2a")
        return

    # Check if at least one field has data to update
    if not new_name and not skills and not task:
        messagebox.showwarning("Input Required", 
            "⚠️ To update a user, please change:\n• Name, OR\n• Skills (comma-separated), OR\n• Add a new task")
        show_message("⚠️ Please enter name, skills, or task to update!", "#b02a2a")
        return

    try:
        updates_made = []
        user_to_update = old_user_name  # Track which user name to use for operations

        # CASE 1: Handle name change
        if new_name and new_name != old_user_name:
            try:
                # Find the user's current data
                user_data = None
                for doc in crud.get_tasks():
                    if doc.get("name") == old_user_name:
                        user_data = doc.copy()
                        break

                if not user_data:
                    messagebox.showerror("Error", f"❌ User '{old_user_name}' not found!")
                    return

                # Prepare new user data, preserving existing data where not updated
                new_skills = [s.strip() for s in skills.split(",") if s.strip()] if skills else user_data.get("skills", [])
                new_tasks = user_data.get("tasks", [])

                # Delete old user
                crud.delete_task(old_user_name)

                # Create new user with updated data
                crud.add_task({
                    "name": new_name,
                    "skills": new_skills,
                    "tasks": new_tasks
                })

                updates_made.append(f"name: {old_user_name} → {new_name}")
                user_to_update = new_name
                current_selected_user = new_name
                print(f"✓ Updated name from {old_user_name} to {new_name}")
            except Exception as name_error:
                print(f"✗ Error updating name: {name_error}")
                raise

        # CASE 2: Update skills only (if name not changed)
        if skills and (not new_name or new_name == old_user_name):
            try:
                new_skills = [s.strip() for s in skills.split(",") if s.strip()]
                crud.update_task(old_user_name, {"skills": new_skills})
                updates_made.append("skills")
                print(f"✓ Updated skills for {old_user_name}")
            except Exception as skill_error:
                print(f"✗ Error updating skills: {skill_error}")
                raise

        # CASE 3: Add new task (independent of name/skills changes)
        if task:
            try:
                crud.add_task_to_user(user_to_update, task, status)
                updates_made.append(f"task '{task}' ({status})")
                print(f"✓ Added task to {user_to_update}")
            except Exception as task_error:
                print(f"✗ Error adding task: {task_error}")
                raise

        if updates_made:
            refresh_table()
            success_msg = f"✅ Updated: {', '.join(updates_made)}"
            messagebox.showinfo("Success", success_msg)
            show_message(success_msg, "#1a6e1a")
            clear_form()
        
    except Exception as e:
        error_msg = f"❌ Error updating user: {str(e)}"
        print(f"ERROR in update_task: {error_msg}")
        messagebox.showerror("Error", error_msg)
        show_message(error_msg, "#b02a2a")

def delete_task():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Selection Required", "⚠️ Please select a user from the table to delete!")
        show_message("⚠️ Please select a user from the table to delete!", "#b02a2a")
        return

    user_name = find_user_from_selection(selected[0])

    if not user_name:
        messagebox.showerror("Error", "❌ No user selected for deletion!")
        show_message("❌ No user selected for deletion!", "#b02a2a")
        return

    # Show confirmation dialog
    confirm = messagebox.askyesno("Confirm Deletion",
                                  f"🗑️ Are you sure you want to delete user '{user_name}' and all their data?\n\nThis action cannot be undone!")

    if not confirm:
        show_message("ℹ️ Deletion cancelled.", "#2d3b6f")
        return

    try:
        crud.delete_task(user_name)
        refresh_table()
        success_msg = f"✅ User '{user_name}' and all their data deleted successfully!"
        messagebox.showinfo("Success", success_msg)
        show_message(success_msg, "#1a6e1a")
        clear_form()
    except Exception as e:
        error_msg = f"❌ Error deleting user: {str(e)}"
        messagebox.showerror("Error", error_msg)
        show_message(error_msg, "#b02a2a")

# New functions for array operations
def add_skill():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Selection Required", "⚠️ Please select a user from the table first!")
        show_message("⚠️ Please select a user from the table first!", "#b02a2a")
        return

    user_name = find_user_from_selection(selected[0])
    skill = skills_entry.get().strip()
    if not skill:
        messagebox.showwarning("Input Required", "⚠️ Please enter a skill to add!")
        show_message("⚠️ Please enter a skill to add!", "#b02a2a")
        return

    try:
        crud.add_skill_to_user(user_name, skill)
        refresh_table()
        success_msg = f"✅ Skill '{skill}' added to {user_name}'s profile!"
        messagebox.showinfo("Success", success_msg)
        show_message(success_msg, "#1a6e1a")
        skills_entry.delete(0, tk.END)
    except Exception as e:
        error_msg = f"❌ Error adding skill: {str(e)}"
        messagebox.showerror("Error", error_msg)
        show_message(error_msg, "#b02a2a")

def remove_skill():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Selection Required", "⚠️ Please select a user from the table first!")
        show_message("⚠️ Please select a user from the table first!", "#b02a2a")
        return

    user_name = find_user_from_selection(selected[0])
    skill = skills_entry.get().strip()
    if not skill:
        messagebox.showwarning("Input Required", "⚠️ Please enter a skill to remove!")
        show_message("⚠️ Please enter a skill to remove!", "#b02a2a")
        return

    try:
        crud.remove_skill_from_user(user_name, skill)
        refresh_table()
        success_msg = f"✅ Skill '{skill}' removed from {user_name}'s profile!"
        messagebox.showinfo("Success", success_msg)
        show_message(success_msg, "#1a6e1a")
        skills_entry.delete(0, tk.END)
    except Exception as e:
        error_msg = f"❌ Error removing skill: {str(e)}"
        messagebox.showerror("Error", error_msg)
        show_message(error_msg, "#b02a2a")

def add_task_to_user():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Selection Required", "⚠️ Please select a user from the table first!")
        show_message("⚠️ Please select a user from the table first!", "#b02a2a")
        return

    user_name = find_user_from_selection(selected[0])
    task = task_entry.get().strip()
    status = status_combo.get()

    if not task:
        messagebox.showwarning("Input Required", "⚠️ Please enter a task title!")
        show_message("⚠️ Please enter a task title!", "#b02a2a")
        return

    try:
        crud.add_task_to_user(user_name, task, status)
        refresh_table()
        success_msg = f"✅ Task '{task}' ({status}) added to {user_name}'s task list!"
        messagebox.showinfo("Success", success_msg)
        show_message(success_msg, "#1a6e1a")
        task_entry.delete(0, tk.END)
    except Exception as e:
        error_msg = f"❌ Error adding task: {str(e)}"
        messagebox.showerror("Error", error_msg)
        show_message(error_msg, "#b02a2a")

def update_task_status():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Selection Required", "⚠️ Please select a user from the table first!")
        show_message("⚠️ Please select a user from the table first!", "#b02a2a")
        return

    user_name = find_user_from_selection(selected[0])
    status = status_combo.get()

    if not user_name:
        messagebox.showerror("Error", "❌ No user selected!")
        show_message("❌ No user selected!", "#b02a2a")
        return

    try:
        crud.update_task_status(user_name, 0, status)
        refresh_table()
        success_msg = f"✅ Task status updated to '{status}' for {user_name}!"
        messagebox.showinfo("Success", success_msg)
        show_message(success_msg, "#1a6e1a")
    except Exception as e:
        error_msg = f"❌ Error updating task status: {str(e)}"
        messagebox.showerror("Error", error_msg)
        show_message(error_msg, "#b02a2a")

def generate_csv_report():
    """Generate a comprehensive CSV report"""
    try:
        data = crud.get_tasks()
        if not data:
            messagebox.showinfo("No Data", "ℹ️ No data available to export!")
            show_message("ℹ️ No data available to export!", "#2d3b6f")
            return

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"task_report_{timestamp}.csv"

        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['User', 'Skills', 'Task_Title', 'Task_Status']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()

            for doc in data:
                user_name = doc.get("name", "")
                skills_str = "; ".join(doc.get("skills", []))
                tasks = doc.get("tasks", [])

                if tasks:
                    for task in tasks:
                        writer.writerow({
                            'User': user_name,
                            'Skills': skills_str,
                            'Task_Title': task.get("title", ""),
                            'Task_Status': task.get("status", "")
                        })
                else:
                    writer.writerow({
                        'User': user_name,
                        'Skills': skills_str,
                        'Task_Title': "",
                        'Task_Status': ""
                    })

        success_msg = f"✅ CSV Report exported successfully as '{filename}'!"
        messagebox.showinfo("Success", success_msg)
        show_message(success_msg, "#1a6e1a")
    except Exception as e:
        error_msg = f"❌ Error generating CSV report: {str(e)}"
        messagebox.showerror("Error", error_msg)
        show_message(error_msg, "#b02a2a")

def generate_aggregation_report():
    """Generate reports using aggregation pipelines and display in a new window"""
    try:
        # Generate report content
        report_content = "TASK MANAGEMENT SYSTEM - ANALYTICS REPORT\n"
        report_content += "=" * 50 + "\n\n"

        # Status Report
        report_content += "TASK STATUS REPORT:\n"
        status_report = crud.get_status_report()
        if status_report:
            for item in status_report:
                report_content += f"  {item['_id']}: {item['count']} tasks\n"
        else:
            report_content += "  No tasks found.\n"
        report_content += "\n"

        # Tasks per User
        report_content += "TASKS PER USER:\n"
        user_report = crud.get_tasks_per_user()
        if user_report:
            for item in user_report:
                report_content += f"  {item['_id']}: {item['total_tasks']} tasks\n"
        else:
            report_content += "  No users found.\n"
        report_content += "\n"

        # Top Skills
        report_content += "TOP SKILLS:\n"
        skills_report = crud.get_top_skills()
        if skills_report:
            for item in skills_report:
                report_content += f"  {item['_id']}: {item['count']} users\n"
        else:
            report_content += "  No skills found.\n"
        report_content += "\n"

        # Completed Tasks Report
        report_content += "COMPLETED TASKS BY USER:\n"
        completed_report = crud.get_completed_tasks_report()
        if completed_report:
            for item in completed_report:
                report_content += f"  {item['user']}: {item['count']} completed tasks\n"
                for task in item['completed_tasks']:
                    report_content += f"    - {task}\n"
        else:
            report_content += "  No completed tasks found.\n"
        report_content += "\n"

        # Productivity Report
        report_content += "PRODUCTIVITY REPORT:\n"
        productivity_report = crud.get_productivity_report()
        if productivity_report:
            for item in productivity_report:
                report_content += f"  {item['user']} (Total: {item['total_tasks']} tasks):\n"
                for breakdown in item['task_breakdown']:
                    report_content += f"    {breakdown['status']}: {breakdown['count']}\n"
        else:
            report_content += "  No productivity data found.\n"
        report_content += "\n"

        # Display in a new window
        report_window = tk.Toplevel(root)
        report_window.title("📈 Analytics Report")
        report_window.geometry("700x600")
        report_window.configure(bg="#eef4ff")

        # Header
        header = tk.Label(
            report_window,
            text="📈 Analytics Report",
            font=("Segoe UI", 14, "bold"),
            bg="#4a7cff",
            fg="white",
            pady=10
        )
        header.pack(fill=tk.X)

        # Text widget with scrollbar
        text_frame = tk.Frame(report_window, bg="#eef4ff")
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        text_widget = tk.Text(
            text_frame,
            wrap=tk.WORD,
            bg="white",
            fg="#2d3b6f",
            font=("Consolas", 10),
            yscrollcommand=scrollbar.set,
            relief="flat",
            bd=1
        )
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=text_widget.yview)

        # Insert report content
        text_widget.insert(tk.END, report_content)
        text_widget.config(state=tk.DISABLED)  # Make read-only

        # Footer with button
        footer_frame = tk.Frame(report_window, bg="#eef4ff")
        footer_frame.pack(fill=tk.X, padx=10, pady=10)

        close_button = create_styled_button(
            footer_frame,
            "✖️ Close",
            "#e74c3c",
            "#ffffff",
            command=report_window.destroy,
            width=20
        )
        close_button.pack(side=tk.RIGHT)

        success_msg = f"✅ Analytics report generated and displayed!"
        show_message(success_msg, "#1a6e1a")

    except Exception as e:
        error_msg = f"❌ Error generating analytics report: {str(e)}"
        messagebox.showerror("Error", error_msg)
        show_message(error_msg, "#b02a2a")

# ---------------------------
# Bindings
# ---------------------------
add_button.config(command=add_task)
update_button.config(command=update_task)
delete_button.config(command=delete_task)
add_skill_button.config(command=add_skill)
remove_skill_button.config(command=remove_skill)
add_task_button.config(command=add_task_to_user)
update_status_button.config(command=update_task_status)
csv_report_button.config(command=generate_csv_report)
agg_report_button.config(command=generate_aggregation_report)

refresh_table()
root.mainloop()