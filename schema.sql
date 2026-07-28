-- ============================================================
-- GOA TOURISM RECOMMENDATION SYSTEM - DATABASE SCHEMA
-- ============================================================

DROP TABLE IF EXISTS Reviews;
DROP TABLE IF EXISTS Places;
DROP TABLE IF EXISTS Categories;

-- 1. CATEGORIES TABLE
CREATE TABLE Categories (
    category_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL UNIQUE
);

-- 2. PLACES TABLE
CREATE TABLE Places (
    place_id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name            TEXT NOT NULL,
    category_id     INTEGER NOT NULL,
    location_area   TEXT NOT NULL,      -- North Goa / South Goa
    rating          REAL NOT NULL,      -- out of 5.0
    entry_fee       INTEGER NOT NULL,   -- in INR, 0 = free
    visit_duration  REAL NOT NULL,      -- approx hours needed
    best_season     TEXT NOT NULL,
    description     TEXT NOT NULL,
    FOREIGN KEY (category_id) REFERENCES Categories(category_id)
);

-- 3. REVIEWS TABLE
CREATE TABLE Reviews (
    review_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    place_id      INTEGER NOT NULL,
    reviewer_name TEXT NOT NULL,
    rating        INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comment       TEXT,
    FOREIGN KEY (place_id) REFERENCES Places(place_id)
);

-- ============================================================
-- SEED DATA: CATEGORIES
-- ============================================================
INSERT INTO Categories (category_name) VALUES
('Beach'),
('Fort'),
('Religious'),
('Waterfall'),
('Nightlife'),
('Nature & Wildlife'),
('Market'),
('Adventure'),
('Museum');

-- ============================================================
-- SEED DATA: PLACES (25 real Goa tourist spots)
-- ============================================================
INSERT INTO Places (name, category_id, location_area, rating, entry_fee, visit_duration, best_season, description) VALUES
('Baga Beach', 1, 'North Goa', 4.3, 0, 3, 'Nov-Feb', 'Popular beach known for water sports, shacks and vibrant nightlife.'),
('Calangute Beach', 1, 'North Goa', 4.2, 0, 3, 'Nov-Feb', 'Largest beach in North Goa, great for families and casual strolls.'),
('Anjuna Beach', 1, 'North Goa', 4.4, 0, 2.5, 'Nov-Feb', 'Famous for its flea market, trance parties and laid-back vibe.'),
('Palolem Beach', 1, 'South Goa', 4.6, 0, 3, 'Nov-Feb', 'Crescent-shaped, calm beach ideal for relaxation and kayaking.'),
('Vagator Beach', 1, 'North Goa', 4.4, 0, 2.5, 'Nov-Feb', 'Scenic red cliffs overlooking the Arabian Sea, quieter than Baga.'),
('Arambol Beach', 1, 'North Goa', 4.5, 0, 3, 'Nov-Feb', 'Bohemian beach popular with backpackers, known for its sunset drum circle.'),
('Butterfly Beach', 1, 'South Goa', 4.3, 0, 2, 'Nov-Feb', 'Secluded beach accessible only by boat, named for butterflies in the area.'),
('Fort Aguada', 2, 'North Goa', 4.4, 25, 1.5, 'Oct-Mar', '17th-century Portuguese fort with a lighthouse and sea views.'),
('Chapora Fort', 2, 'North Goa', 4.1, 0, 1, 'Oct-Mar', 'Hilltop fort famous for its appearance in the movie Dil Chahta Hai.'),
('Cabo de Rama Fort', 2, 'South Goa', 4.2, 0, 1.5, 'Oct-Mar', 'Historic cliffside fort with panoramic coastal views.'),
('Reis Magos Fort', 2, 'North Goa', 4.3, 25, 1, 'Oct-Mar', 'Restored fort and museum overlooking the Mandovi River.'),
('Basilica of Bom Jesus', 3, 'North Goa', 4.6, 0, 1, 'Oct-Mar', 'UNESCO World Heritage church holding the relics of St. Francis Xavier.'),
('Se Cathedral', 3, 'North Goa', 4.5, 0, 1, 'Oct-Mar', 'One of the largest churches in Asia, built in Portuguese-Gothic style.'),
('Shri Mangeshi Temple', 3, 'North Goa', 4.5, 0, 1, 'Oct-Mar', 'Prominent Hindu temple with distinctive architecture, dedicated to Lord Shiva.'),
('Dudhsagar Waterfalls', 4, 'South Goa', 4.7, 50, 4, 'Jun-Sep', 'One of India''s tallest waterfalls, framed by dense forest.'),
('Tito''s Lane', 5, 'North Goa', 4.0, 0, 3, 'Nov-Feb', 'Iconic nightlife strip in Baga with clubs, bars and live music.'),
('Anjuna Flea Market', 7, 'North Goa', 4.2, 0, 2, 'Nov-Apr', 'Weekly Wednesday market selling handicrafts, clothes and souvenirs.'),
('Mapusa Market', 7, 'North Goa', 4.0, 0, 1.5, 'Nov-Apr', 'Local Friday market for spices, cashews and everyday goods.'),
('Dona Paula', 1, 'North Goa', 4.0, 0, 1.5, 'Nov-Feb', 'Viewpoint where the Mandovi and Zuari rivers meet the sea.'),
('Salim Ali Bird Sanctuary', 6, 'North Goa', 4.0, 20, 2, 'Oct-Mar', 'Mangrove sanctuary on Chorao Island, home to migratory birds.'),
('Bhagwan Mahavir Wildlife Sanctuary', 6, 'South Goa', 4.3, 20, 3, 'Oct-Mar', 'Forest sanctuary near Dudhsagar with trekking trails and wildlife.'),
('Big Foot Museum', 9, 'South Goa', 4.1, 100, 1.5, 'Oct-Mar', 'Open-air museum showcasing rural Goan life and history.'),
('Ancestral Goa', 9, 'South Goa', 4.0, 100, 1.5, 'Oct-Mar', 'Cultural park depicting traditional Goan village life.'),
('Grand Island', 8, 'South Goa', 4.5, 1500, 4, 'Oct-May', 'Popular scuba diving and snorkeling spot off the South Goa coast.'),
('Spice Plantation Tour (Sahakari)', 6, 'South Goa', 4.2, 400, 2.5, 'Oct-Mar', 'Guided tour through spice farms with a traditional Goan lunch.');

-- ============================================================
-- SEED DATA: SAMPLE REVIEWS
-- ============================================================
INSERT INTO Reviews (place_id, reviewer_name, rating, comment) VALUES
(1, 'Rahul S.', 4, 'Great vibe but crowded in peak season.'),
(1, 'Aisha K.', 5, 'Loved the water sports here!'),
(4, 'Meera P.', 5, 'Most peaceful beach in Goa.'),
(4, 'Vikram T.', 4, 'Worth the drive down south.'),
(12, 'John D.', 5, 'Beautiful architecture and history.'),
(15, 'Sneha R.', 5, 'Trek was tough but the falls are stunning.'),
(15, 'Arjun M.', 4, 'Jeep ride was bumpy but fun.'),
(24, 'Priya N.', 5, 'Amazing underwater visibility for diving.'),
(9, 'Karan V.', 4, 'Nice sunset point, gets crowded on weekends.');
