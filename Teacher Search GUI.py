import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd

# --- Load data ---
teachers = pd.read_csv("teachers.csv")
staffroom = pd.read_csv("staffroom.csv")

# --- Helper functions ---
def get_location_for_stream(stream):
    row = staffroom[staffroom["stream"].str.upper() == stream.upper()]
    return row.iloc[0]["location"] if not row.empty else "Unknown"

def find_teachers_by_stream(stream):
    return teachers[teachers["class"].str.endswith(stream.upper())]

def find_teachers_by_location(location):
    row = staffroom[staffroom["location"].str.lower() == location.lower()]
    if row.empty:
        return pd.DataFrame()
    return find_teachers_by_stream(row.iloc[0]["stream"])

def find_teacher_by_name(name):
    return teachers[teachers["teacher_name"] == name]

# --- GUI Logic ---
def update_dropdown(*args):
    """Update dropdown based on selected lookup method."""
    choice = method.get()
    if choice == "Name":
        values = sorted(teachers["teacher_name"].unique())
    elif choice == "Stream":
        values = sorted(staffroom["stream"].unique())
    elif choice == "Location":
        values = sorted(staffroom["location"].unique())
    else:
        values = []
    combo["values"] = values
    if values:
        combo.current(0)

def perform_lookup():
    """Perform search and display user-friendly results."""
    query = combo.get().strip()
    if not query:
        messagebox.showwarning("Input Required", "Please select a value.")
        return

    choice = method.get()
    if choice == "Name":
        result = find_teacher_by_name(query)
    elif choice == "Stream":
        result = find_teachers_by_stream(query)
    elif choice == "Location":
        result = find_teachers_by_location(query)
    else:
        messagebox.showerror("Error", "Please select a lookup method.")
        return

    text_result.config(state="normal")
    text_result.delete(1.0, tk.END)

    if result.empty:
        text_result.insert(tk.END, f"No records found for '{query}'.")
    else:
        text_result.insert(tk.END, f"🔍 Showing results for '{query}' ({choice}):\n")
        text_result.insert(tk.END, "-" * 60 + "\n")
        for _, row in result.iterrows():
            name = row["teacher_name"]
            cls = row["class"]
            location = get_location_for_stream(cls[-1])
            text_result.insert(
                tk.END,
                f"👩‍🏫 {name}\n   • Class: {cls}\n   • Staffroom: {location}\n\n"
            )
    text_result.config(state="disabled")

def clear_results():
    text_result.config(state="normal")
    text_result.delete(1.0, tk.END)
    text_result.config(state="disabled")

# --- GUI Setup ---
root = tk.Tk()
root.title("🏫 Staffroom Lookup System")
root.geometry("550x500")
root.configure(bg="#f2f5f7")

# --- Main frame ---
frame = ttk.Frame(root, padding=15)
frame.pack(fill="both", expand=True)

# --- Title ---
title_label = ttk.Label(
    frame, text="Staffroom Lookup System", font=("Helvetica", 16, "bold")
)
title_label.pack(pady=10)

# --- Method selection ---
method = tk.StringVar(value="Name")
method.trace_add("write", update_dropdown)

method_frame = ttk.Frame(frame)
method_frame.pack(pady=5, anchor="w")

ttk.Label(method_frame, text="Lookup by:").pack(side="left", padx=(0, 8))
ttk.OptionMenu(method_frame, method, "Name", "Name", "Stream", "Location").pack(side="left")

# --- Dropdown for value selection ---
ttk.Label(frame, text="Select Value:").pack(anchor="w", pady=(10, 2))
combo = ttk.Combobox(frame, state="readonly", width=45)
combo.pack(anchor="w", pady=2)

# --- Buttons ---
btn_frame = ttk.Frame(frame)
btn_frame.pack(pady=10)
ttk.Button(btn_frame, text="🔎 Search", command=perform_lookup).pack(side="left", padx=5)
ttk.Button(btn_frame, text="🧹 Clear", command=clear_results).pack(side="left", padx=5)

# --- Scrollable results area ---
text_frame = ttk.Frame(frame)
text_frame.pack(fill="both", expand=True, pady=10)

scrollbar = ttk.Scrollbar(text_frame)
scrollbar.pack(side="right", fill="y")

text_result = tk.Text(
    text_frame,
    wrap="word",
    height=15,
    yscrollcommand=scrollbar.set,
    font=("Courier New", 11),
    bg="#ffffff",
    relief="solid",
    borderwidth=1,
)
text_result.pack(fill="both", expand=True)
text_result.config(state="disabled")

scrollbar.config(command=text_result.yview)

# Initialize dropdown values
update_dropdown()

root.mainloop()
