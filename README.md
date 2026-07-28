# 🌴 Goa Tourism Recommendation System
### College Mini-Project — SQL (SQLite) + Python (Tkinter GUI)

A simple tourism recommendation system that suggests places to visit in
Goa based on **category, location, budget, and rating** — built with SQL
for data storage and Python for the user interface.

---

## 📁 Project Files

| File | Purpose |
|---|---|
| `schema.sql` | SQL script — creates the tables and inserts 25 real Goa places (with categories & reviews) |
| `create_database.py` | Python script that runs `schema.sql` to build `goa_tourism.db` |
| `app.py` | The GUI application (Tkinter) — this is what the user runs and interacts with |
| `goa_tourism.db` | The actual SQLite database file (auto-created — don't edit by hand) |

---

## 🗂️ Database Design (ER Overview)

```
Categories (category_id PK, category_name)
        │
        │ 1-to-many
        ▼
Places (place_id PK, name, category_id FK, location_area,
        rating, entry_fee, visit_duration, best_season, description)
        │
        │ 1-to-many
        ▼
Reviews (review_id PK, place_id FK, reviewer_name, rating, comment)
```

- **Categories** → Beach, Fort, Religious, Waterfall, Nightlife, Nature & Wildlife, Market, Adventure, Museum
- **Places** → 25 real Goa locations (Baga Beach, Dudhsagar Falls, Fort Aguada, etc.)
- **Reviews** → user-submitted ratings/comments tied to a place (demonstrates `INSERT` + `AVG()`)

---

## ⚙️ Step-by-Step: How To Run This Project

### Step 1 — Install Python
Make sure Python 3.8+ is installed. Check with:
```bash
python3 --version
```
`sqlite3` is built into Python, so no extra install needed for the database.

**Linux users only:** Tkinter sometimes isn't bundled by default. If `app.py`
gives a `No module named tkinter` error, install it with:
```bash
sudo apt install python3-tk
```
(Windows and Mac installers already include Tkinter — nothing to do there.)

### Step 2 — Put all 3 files in one folder
Place `schema.sql`, `create_database.py`, and `app.py` in the same folder.

### Step 3 — Build the database
Open a terminal in that folder and run:
```bash
python3 create_database.py
```
You should see:
```
Database 'goa_tourism.db' created successfully!
  -> 9 categories
  -> 25 places
  -> 9 reviews
```
This creates `goa_tourism.db` — a real SQLite database file you can also
open in **DB Browser for SQLite** to show your professor the raw tables.

### Step 4 — Launch the app
```bash
python3 app.py
```
A window opens with two tabs:
1. **Get Recommendations** — pick a category/location, set a max budget and
   minimum rating, click "Find Recommendations" to see a ranked table of
   matching places. Click any row to see its full description and average
   visitor rating.
2. **Add a Review** — pick a place, enter your name, a rating (1–5), and a
   comment — this runs a live SQL `INSERT` into the `Reviews` table.

---

## 🧠 How the Recommendation Logic Works

The core query (in `app.py`, function `get_recommendations`) is a standard
SQL filter + join + sort:

```sql
SELECT p.name, c.category_name, p.location_area, p.rating, p.entry_fee, ...
FROM Places p
JOIN Categories c ON p.category_id = c.category_id
WHERE p.entry_fee <= ?         -- user's budget
  AND p.rating >= ?            -- user's minimum rating
  AND c.category_name = ?      -- user's chosen category (optional)
  AND p.location_area = ?      -- North/South Goa (optional)
ORDER BY p.rating DESC;
```

This is a **content-based filtering** approach: instead of comparing users
to each other (collaborative filtering, which needs lots of user history),
it recommends places whose *attributes* (category, price, rating, location)
match what the user asked for. This is the simplest and most common
approach for a first recommendation-system project.

---

## 🎤 Likely Viva / Demo Questions & Answers

**Q: Why SQLite instead of MySQL/PostgreSQL?**
A: SQLite needs no server setup — the whole database is one `.db` file,
which makes it ideal for a self-contained college project that runs
anywhere Python runs.

**Q: What type of recommendation system is this?**
A: Content-based filtering — recommendations are based on matching place
attributes (category, rating, budget) to the user's stated preferences,
not on other users' behavior.

**Q: How would you extend this to collaborative filtering?**
A: Add a `Users` table and track which places each user visited/liked,
then recommend places liked by *similar* users (e.g., using cosine
similarity on rating vectors) instead of just filtering by attributes.

**Q: What SQL concepts does this project demonstrate?**
A: `CREATE TABLE`, primary/foreign keys, `JOIN`, `WHERE` with multiple
conditions, `ORDER BY`, `INSERT`, and aggregate functions (`AVG`, `COUNT`)
for the reviews feature.

**Q: How is the GUI connected to the database?**
A: Through Python's built-in `sqlite3` module — `app.py` opens a
connection, runs parameterized queries (using `?` placeholders to prevent
SQL injection), and displays results in a Tkinter `Treeview` table.

---

## 🚀 Easy Ways to Extend This Project (for extra credit)

- Add a **budget slider** with a min AND max range, not just max.
- Add a **"favorites" / trip-planner** table so users can save a shortlist.
- Add **images** of each place (Tkinter `PhotoImage`) next to the description.
- Add **sorting options** (by price, by duration) in the results table.
- Weight recommendations by **average review rating** (from the `Reviews`
  table) instead of just the static `rating` column.
