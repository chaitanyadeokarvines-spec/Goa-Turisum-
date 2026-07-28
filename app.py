"""
app.py
------
Goa Tourism Recommendation System - Simple GUI (Tkinter + SQLite)

Run this AFTER running create_database.py at least once.
    python3 app.py
"""

import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

DB_NAME = "goa_tourism.db"


# ----------------------------------------------------------------
# DATABASE HELPER FUNCTIONS
# ----------------------------------------------------------------
def get_connection():
    return sqlite3.connect(DB_NAME)


def get_categories():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT category_name FROM Categories ORDER BY category_name")
    categories = [row[0] for row in cur.fetchall()]
    conn.close()
    return categories


def get_recommendations(category, max_budget, min_rating, location):
    """
    Core recommendation query.
    Filters Places by category, entry_fee, rating and location,
    and orders results by rating (best matches first).
    """
    conn = get_connection()
    cur = conn.cursor()

    query = """
        SELECT p.place_id, p.name, c.category_name, p.location_area,
               p.rating, p.entry_fee, p.visit_duration, p.best_season, p.description
        FROM Places p
        JOIN Categories c ON p.category_id = c.category_id
        WHERE p.entry_fee <= ?
          AND p.rating >= ?
    """
    params = [max_budget, min_rating]

    if category != "All":
        query += " AND c.category_name = ?"
        params.append(category)

    if location != "All":
        query += " AND p.location_area = ?"
        params.append(location)

    query += " ORDER BY p.rating DESC"

    cur.execute(query, params)
    results = cur.fetchall()
    conn.close()
    return results


def get_avg_review(place_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT AVG(rating), COUNT(*) FROM Reviews WHERE place_id = ?", (place_id,))
    avg, count = cur.fetchone()
    conn.close()
    if count == 0:
        return None, 0
    return round(avg, 1), count


def add_review(place_id, reviewer_name, rating, comment):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO Reviews (place_id, reviewer_name, rating, comment) VALUES (?, ?, ?, ?)",
        (place_id, reviewer_name, rating, comment),
    )
    conn.commit()
    conn.close()


def get_all_place_names():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT place_id, name FROM Places ORDER BY name")
    rows = cur.fetchall()
    conn.close()
    return rows


# ----------------------------------------------------------------
# MAIN APPLICATION
# ----------------------------------------------------------------
class GoaTourismApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Goa Tourism Recommendation System")
        self.root.geometry("900x600")
        self.root.configure(bg="#f0f4f7")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", rowheight=26, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

        title = tk.Label(
            root, text="🌴 Goa Tourism Recommendation System",
            font=("Segoe UI", 18, "bold"), bg="#f0f4f7", fg="#12414f"
        )
        title.pack(pady=10)

        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.recommend_tab = ttk.Frame(notebook)
        self.review_tab = ttk.Frame(notebook)
        notebook.add(self.recommend_tab, text="Get Recommendations")
        notebook.add(self.review_tab, text="Add a Review")

        self.build_recommend_tab()
        self.build_review_tab()

    # --------------------------------------------------------
    def build_recommend_tab(self):
        frame = self.recommend_tab

        filter_frame = tk.Frame(frame, bg="#f0f4f7")
        filter_frame.pack(fill="x", padx=10, pady=10)

        # Category filter
        tk.Label(filter_frame, text="Category:", bg="#f0f4f7").grid(row=0, column=0, sticky="w", padx=5)
        self.category_var = tk.StringVar(value="All")
        categories = ["All"] + get_categories()
        self.category_combo = ttk.Combobox(
            filter_frame, textvariable=self.category_var, values=categories, state="readonly", width=18
        )
        self.category_combo.grid(row=0, column=1, padx=5)

        # Location filter
        tk.Label(filter_frame, text="Location:", bg="#f0f4f7").grid(row=0, column=2, sticky="w", padx=5)
        self.location_var = tk.StringVar(value="All")
        self.location_combo = ttk.Combobox(
            filter_frame, textvariable=self.location_var,
            values=["All", "North Goa", "South Goa"], state="readonly", width=15
        )
        self.location_combo.grid(row=0, column=3, padx=5)

        # Budget filter
        tk.Label(filter_frame, text="Max Entry Fee (₹):", bg="#f0f4f7").grid(row=1, column=0, sticky="w", padx=5, pady=8)
        self.budget_var = tk.IntVar(value=1500)
        tk.Spinbox(filter_frame, from_=0, to=2000, increment=50, textvariable=self.budget_var, width=10).grid(
            row=1, column=1, padx=5
        )

        # Minimum rating filter
        tk.Label(filter_frame, text="Min Rating:", bg="#f0f4f7").grid(row=1, column=2, sticky="w", padx=5, pady=8)
        self.rating_var = tk.DoubleVar(value=4.0)
        tk.Spinbox(
            filter_frame, from_=0, to=5, increment=0.1, textvariable=self.rating_var, width=10, format="%.1f"
        ).grid(row=1, column=3, padx=5)

        search_btn = tk.Button(
            filter_frame, text="🔍 Find Recommendations", bg="#12414f", fg="white",
            font=("Segoe UI", 10, "bold"), command=self.search_places
        )
        search_btn.grid(row=0, column=4, rowspan=2, padx=15)

        # Results table
        columns = ("name", "category", "location", "rating", "fee", "duration", "season")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings", height=12)
        headings = {
            "name": "Place", "category": "Category", "location": "Location",
            "rating": "Rating", "fee": "Entry Fee (₹)", "duration": "Duration (hrs)", "season": "Best Season"
        }
        widths = {"name": 180, "category": 110, "location": 90, "rating": 60, "fee": 90, "duration": 100, "season": 90}
        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="center")
        self.tree.column("name", anchor="w")
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.show_description)

        # Description box
        self.desc_text = tk.Text(frame, height=4, wrap="word", font=("Segoe UI", 10), bg="#ffffff")
        self.desc_text.pack(fill="x", padx=10, pady=(0, 10))
        self.desc_text.insert("1.0", "Select a place above to see its description and average review rating.")
        self.desc_text.config(state="disabled")

        self.place_data = {}  # maps tree row id -> full row tuple

        self.search_places()  # show initial results

    def search_places(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        self.place_data.clear()

        results = get_recommendations(
            self.category_var.get(), self.budget_var.get(), self.rating_var.get(), self.location_var.get()
        )

        if not results:
            messagebox.showinfo("No Results", "No places match these filters. Try loosening them.")
            return

        for row in results:
            place_id, name, category, location, rating, fee, duration, season, description = row
            item_id = self.tree.insert(
                "", "end",
                values=(name, category, location, rating, fee, duration, season)
            )
            self.place_data[item_id] = row

    def show_description(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        row = self.place_data[selected[0]]
        place_id, name, category, location, rating, fee, duration, season, description = row
        avg, count = get_avg_review(place_id)
        review_text = f" | Avg. visitor review: {avg}/5 from {count} review(s)" if count else " | No visitor reviews yet"

        self.desc_text.config(state="normal")
        self.desc_text.delete("1.0", "end")
        self.desc_text.insert("1.0", f"{name}: {description}{review_text}")
        self.desc_text.config(state="disabled")

    # --------------------------------------------------------
    def build_review_tab(self):
        frame = self.review_tab
        pad = {"padx": 10, "pady": 8}

        tk.Label(frame, text="Add a Review for a Place", font=("Segoe UI", 13, "bold")).grid(
            row=0, column=0, columnspan=2, **pad
        )

        tk.Label(frame, text="Place:").grid(row=1, column=0, sticky="w", **pad)
        self.review_place_var = tk.StringVar()
        places = get_all_place_names()
        self.place_lookup = {name: pid for pid, name in places}
        self.review_place_combo = ttk.Combobox(
            frame, textvariable=self.review_place_var,
            values=[name for _, name in places], state="readonly", width=35
        )
        self.review_place_combo.grid(row=1, column=1, **pad)

        tk.Label(frame, text="Your Name:").grid(row=2, column=0, sticky="w", **pad)
        self.reviewer_name_var = tk.StringVar()
        tk.Entry(frame, textvariable=self.reviewer_name_var, width=37).grid(row=2, column=1, **pad)

        tk.Label(frame, text="Rating (1-5):").grid(row=3, column=0, sticky="w", **pad)
        self.review_rating_var = tk.IntVar(value=5)
        tk.Spinbox(frame, from_=1, to=5, textvariable=self.review_rating_var, width=10).grid(
            row=3, column=1, sticky="w", **pad
        )

        tk.Label(frame, text="Comment:").grid(row=4, column=0, sticky="nw", **pad)
        self.review_comment_text = tk.Text(frame, width=38, height=4)
        self.review_comment_text.grid(row=4, column=1, **pad)

        tk.Button(
            frame, text="Submit Review", bg="#12414f", fg="white",
            font=("Segoe UI", 10, "bold"), command=self.submit_review
        ).grid(row=5, column=0, columnspan=2, pady=15)

    def submit_review(self):
        place_name = self.review_place_var.get()
        reviewer = self.reviewer_name_var.get().strip()
        rating = self.review_rating_var.get()
        comment = self.review_comment_text.get("1.0", "end").strip()

        if not place_name or not reviewer:
            messagebox.showwarning("Missing Info", "Please select a place and enter your name.")
            return

        place_id = self.place_lookup[place_name]
        add_review(place_id, reviewer, rating, comment)
        messagebox.showinfo("Thank You!", f"Your review for '{place_name}' was added.")

        # reset form
        self.reviewer_name_var.set("")
        self.review_comment_text.delete("1.0", "end")
        self.review_rating_var.set(5)


if __name__ == "__main__":
    import os
    if not os.path.exists(DB_NAME):
        messagebox.showerror(
            "Database Not Found",
            f"'{DB_NAME}' not found.\nPlease run create_database.py first."
        )
    else:
        root = tk.Tk()
        app = GoaTourismApp(root)
        root.mainloop()
