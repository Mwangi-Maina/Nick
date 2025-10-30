import csv
import pandas as pd

# --- Step 0: Load data from CSV files ---
teachers = pd.read_csv("teachers.csv")
staffroom = pd.read_csv("staffroom.csv")

# Helper functions
def get_location_for_stream(stream):
    """Return the staffroom location for a given stream letter."""
    row = staffroom[staffroom["stream"].str.upper() == stream.upper()]
    return row.iloc[0]["location"] if not row.empty else "Unknown"

def find_teachers_by_stream(stream):
    """Return all teachers handling that stream."""
    stream = stream.upper()
    matches = teachers[teachers["class"].str.endswith(stream)]
    return matches

def find_teachers_by_location(location):
    """Return all teachers whose stream sits in a given location."""
    row = staffroom[staffroom["location"].str.lower() == location.lower()]
    if row.empty:
        return pd.DataFrame()
    stream = row.iloc[0]["stream"]
    return find_teachers_by_stream(stream)

def find_teacher_by_name(name):
    """Return teacher info by partial name match."""
    name = name.lower()
    matches = teachers[teachers["teacher_name"].str.lower().str.contains(name)]
    return matches

# --- Step 1: Choose lookup method ---
print("===== STAFFROOM LOOKUP SYSTEM =====")
print("Choose lookup method:")
print("1. By Teacher's Name")
print("2. By Stream (e.g., B, S, W, R, G, Y)")
print("3. By Staffroom Location")
choice = input("Enter choice (1/2/3): ").strip()

# --- Step 2: Enter selection based on choice ---
if choice == "1":
    query = input("\nEnter teacher's name (or part of it): ").strip()
    result = find_teacher_by_name(query)
elif choice == "2":
    print("\nAvailable Streams: B, S, W, R, G, Y")
    stream = input("Enter stream letter: ").strip().upper()
    result = find_teachers_by_stream(stream)
elif choice == "3":
    print("\nAvailable Locations:")
    for loc in staffroom["location"]:
        print(" -", loc)
    location = input("\nEnter location exactly as shown: ").strip()
    result = find_teachers_by_location(location)
else:
    print("Invalid choice. Please restart.")
    exit()

# --- Step 3: Display Results ---
if result.empty:
    print("\nNo matching records found.")
else:
    print("\n=== RESULTS ===")
    for _, row in result.iterrows():
        name = row["teacher_name"]
        class_code = row["class"]
        location = get_location_for_stream(class_code[-1])
        print(f"{name}  |  Class: {class_code}  |  Staffroom: {location}")
