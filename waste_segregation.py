# -*- coding: utf-8 -*-
"""
Created on Fri May 15 12:48:32 2026

@author: hp
"""

# ==========================================================
# ADVANCED SMART WASTE SEGREGATION & COLLECTION SYSTEM
# Hackathon Project using Python Tkinter
# Runs on Spyder IDE
# ==========================================================

import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import random

# ==========================================================
# DATABASE
# ==========================================================

waste_data = {

    "plastic bottle": {
        "category": "Plastic Waste",
        "bin": "Blue Bin",
        "recyclable": "Yes",
        "points": 10,
        "tip": "Recycle plastics to reduce pollution."
    },

    "banana peel": {
        "category": "Wet Waste",
        "bin": "Green Bin",
        "recyclable": "Compost",
        "points": 8,
        "tip": "Can be converted into natural compost."
    },

    "battery": {
        "category": "E-Waste",
        "bin": "Red Bin",
        "recyclable": "Special Recycling",
        "points": 20,
        "tip": "Do not throw batteries into normal bins."
    },

    "paper": {
        "category": "Dry Waste",
        "bin": "Blue Bin",
        "recyclable": "Yes",
        "points": 5,
        "tip": "Reuse paper whenever possible."
    },

    "food waste": {
        "category": "Wet Waste",
        "bin": "Green Bin",
        "recyclable": "Compost",
        "points": 7,
        "tip": "Food waste helps produce organic fertilizer."
    },

    "glass bottle": {
        "category": "Glass Waste",
        "bin": "Yellow Bin",
        "recyclable": "Yes",
        "points": 12,
        "tip": "Glass can be recycled many times."
    },

    "mobile charger": {
        "category": "E-Waste",
        "bin": "Red Bin",
        "recyclable": "Special Recycling",
        "points": 25,
        "tip": "Electronic waste should go to authorized centers."
    }
}

# ==========================================================
# GLOBAL VARIABLES
# ==========================================================

total_items = 0
eco_points = 0

# ==========================================================
# FUNCTIONS
# ==========================================================

def classify_waste():

    global total_items
    global eco_points

    item = entry.get().lower().strip()

    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    if item in waste_data:

        data = waste_data[item]

        total_items += 1
        eco_points += data["points"]

        # Random truck availability
        truck_status = random.choice(
            ["Available", "On the Way", "Collection Scheduled"]
        )

        # Carbon saving estimate
        carbon_saved = random.randint(1, 10)

        result = f"""
SMART WASTE ANALYSIS REPORT
================================================

Waste Item: {item.upper()}

Waste Category: {data['category']}

Recommended Bin: {data['bin']}

Recyclable: {data['recyclable']}

Eco Reward Points Earned: {data['points']}

Collection Status: {truck_status}

Estimated Carbon Saved: {carbon_saved} kg CO2

Eco Tip:
{data['tip']}

Checked Time:
{current_time}

================================================
        """

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, result)

        # Update statistics
        stats_label.config(
            text=f"""
Total Waste Items: {total_items}

Total Eco Points: {eco_points}
"""
        )

        # Achievement System
        if eco_points >= 50:
            achievement_label.config(
                text="🏆 Eco Hero Achievement Unlocked!",
                fg="green"
            )

    else:

        messagebox.showerror(
            "Item Not Found",
            "Waste item not available in database."
        )


# ==========================================================
# CLEAR FUNCTION
# ==========================================================

def clear_data():

    entry.delete(0, tk.END)

    output_box.delete("1.0", tk.END)


# ==========================================================
# EXIT FUNCTION
# ==========================================================

def exit_app():

    confirm = messagebox.askyesno(
        "Exit",
        "Do you want to exit the application?"
    )

    if confirm:
        root.destroy()


# ==========================================================
# MAIN WINDOW
# ==========================================================

root = tk.Tk()

root.title("Advanced Smart Waste Segregation System")

root.geometry("900x700")

root.configure(bg="#d8f3dc")

# ==========================================================
# TITLE
# ==========================================================

title = tk.Label(
    root,
    text="ADVANCED SMART WASTE SEGREGATION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#d8f3dc",
    fg="darkgreen"
)

title.pack(pady=15)

# ==========================================================
# SUBTITLE
# ==========================================================

subtitle = tk.Label(
    root,
    text="Digital Solution for Waste Management & Smart Collection",
    font=("Arial", 13, "italic"),
    bg="#d8f3dc",
    fg="black"
)

subtitle.pack()

# ==========================================================
# INPUT SECTION
# ==========================================================

input_label = tk.Label(
    root,
    text="Enter Waste Item:",
    font=("Arial", 14, "bold"),
    bg="#d8f3dc"
)

input_label.pack(pady=15)

entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 15)
)

entry.pack(pady=10)

# ==========================================================
# BUTTONS
# ==========================================================

button_frame = tk.Frame(root, bg="#d8f3dc")

button_frame.pack(pady=10)

check_btn = tk.Button(
    button_frame,
    text="Analyze Waste",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    padx=15,
    pady=8,
    command=classify_waste
)

check_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12, "bold"),
    bg="orange",
    fg="white",
    padx=20,
    pady=8,
    command=clear_data
)

clear_btn.grid(row=0, column=1, padx=10)

exit_btn = tk.Button(
    button_frame,
    text="Exit",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    padx=20,
    pady=8,
    command=exit_app
)

exit_btn.grid(row=0, column=2, padx=10)

# ==========================================================
# OUTPUT BOX
# ==========================================================

output_box = tk.Text(
    root,
    width=80,
    height=18,
    font=("Courier", 11),
    bg="white",
    fg="black",
    relief="solid",
    bd=2
)

output_box.pack(pady=20)

# ==========================================================
# STATISTICS PANEL
# ==========================================================

stats_title = tk.Label(
    root,
    text="LIVE ECO STATISTICS",
    font=("Arial", 15, "bold"),
    bg="#d8f3dc",
    fg="blue"
)

stats_title.pack()

stats_label = tk.Label(
    root,
    text="""
Total Waste Items: 0

Total Eco Points: 0
""",
    font=("Arial", 13),
    bg="#d8f3dc",
    fg="darkblue"
)

stats_label.pack(pady=10)

# ==========================================================
# ACHIEVEMENT SYSTEM
# ==========================================================

achievement_label = tk.Label(
    root,
    text="",
    font=("Arial", 15, "bold"),
    bg="#d8f3dc"
)

achievement_label.pack(pady=10)

# ==========================================================
# FOOTER
# ==========================================================

footer = tk.Label(
    root,
    text="Hackathon Project | Smart City Waste Management",
    font=("Arial", 11, "italic"),
    bg="#d8f3dc",
    fg="gray"
)

footer.pack(side="bottom", pady=10)

# ==========================================================
# RUN APPLICATION
# ==========================================================

root.mainloop()