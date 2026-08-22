-- ==========================================
-- GlobeTrotter Seed Data
-- ==========================================

-- ==========================================
-- USERS
-- ==========================================

INSERT INTO users (name, email, password)
VALUES
('Demo User', 'demo@globetrotter.com', 'demo_password');


-- ==========================================
-- CITIES
-- ==========================================

INSERT INTO cities (name, country, description, estimated_cost)
VALUES
('Paris', 'France',
 'City of lights, famous for culture, food and history.',
 25000),

('Tokyo', 'Japan',
 'Modern Japanese city known for technology, food and culture.',
 35000),

('Bali', 'Indonesia',
 'Tropical destination known for beaches, temples and nature.',
 20000),

('Rome', 'Italy',
 'Historic city known for ancient architecture, food and art.',
 28000),

('Dubai', 'United Arab Emirates',
 'Modern destination known for luxury, shopping and attractions.',
 30000);


-- ==========================================
-- ACTIVITIES
-- ==========================================

INSERT INTO activities
(city_id, name, description, category, estimated_cost)
VALUES

-- Paris
(1, 'Eiffel Tower',
 'Visit the iconic Eiffel Tower.',
 'Sightseeing',
 2500),

(1, 'Louvre Museum',
 'Explore famous artworks and historical collections.',
 'Culture',
 1800),

(1, 'Paris Food Tour',
 'Explore traditional French food.',
 'Food',
 3000),


-- Tokyo
(2, 'Tokyo Skytree',
 'Enjoy panoramic views of Tokyo.',
 'Sightseeing',
 2200),

(2, 'Shibuya Crossing',
 'Experience one of Tokyo famous city crossings.',
 'City',
 500),

(2, 'Japanese Food Tour',
 'Explore local Japanese cuisine.',
 'Food',
 2500),


-- Bali
(3, 'Uluwatu Temple',
 'Visit the famous temple overlooking the ocean.',
 'Culture',
 1200),

(3, 'Bali Beach Day',
 'Relax and enjoy the beaches of Bali.',
 'Beach',
 1500),

(3, 'Bali Water Activities',
 'Enjoy water-based recreational activities.',
 'Adventure',
 2500),


-- Rome
(4, 'Colosseum',
 'Explore the ancient Roman amphitheatre.',
 'History',
 2000),

(4, 'Roman Forum',
 'Explore the historic center of ancient Rome.',
 'History',
 1500),


-- Dubai
(5, 'Burj Khalifa',
 'Visit one of the world famous skyscrapers.',
 'Sightseeing',
 3000),

(5, 'Dubai Desert Safari',
 'Experience the desert and its surroundings.',
 'Adventure',
 3500);


-- ==========================================
-- DEMO TRIP
-- ==========================================

INSERT INTO trips
(user_id, name, start_date, end_date, description)
VALUES
(
    1,
    'European Escape',
    '2026-06-12',
    '2026-06-20',
    'A multi-city European journey through Paris and Rome.'
);


-- ==========================================
-- TRIP CITIES
-- ==========================================

INSERT INTO trip_cities
(trip_id, city_id, visit_order)
VALUES
(1, 1, 1),
(1, 4, 2);


-- ==========================================
-- TRIP ACTIVITIES
-- ==========================================

INSERT INTO trip_activities
(trip_id, activity_id, activity_date)
VALUES
(1, 1, '2026-06-13'),
(1, 2, '2026-06-14'),
(1, 10, '2026-06-17');


-- ==========================================
-- DEMO EXPENSES
-- ==========================================

INSERT INTO expenses
(trip_id, category, amount, description, expense_date)
VALUES
(1, 'Flight', 30000, 'Round trip flight', '2026-06-12'),

(1, 'Hotel', 25000, 'Hotel accommodation', '2026-06-13'),

(1, 'Food', 8000, 'Food and meals', '2026-06-15'),

(1, 'Activities', 5000, 'Sightseeing and activities', '2026-06-16');


-- ==========================================
-- DEMO SHARING
-- ==========================================

INSERT INTO trip_shares
(trip_id, shared_with_email, permission)
VALUES
(1, 'friend@globetrotter.com', 'view');


-- ==========================================
-- EMERGENCY CONTACT
-- ==========================================

INSERT INTO emergency_contacts
(user_id, name, phone)
VALUES
(1, 'Emergency Contact', '9999999999');