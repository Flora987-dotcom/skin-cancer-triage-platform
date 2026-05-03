INSERT INTO users (name, email, password_hash, role)
VALUES
    ('Demo Patient', 'patient@example.com', 'demo_hash', 'patient'),
    ('Dr. Priya Sharma', 'doctor@example.com', 'demo_hash', 'doctor'),
    ('Admin User', 'admin@example.com', 'demo_hash', 'admin');

INSERT INTO patient_profiles (user_id, age, gender, phone, address, medical_history, consent_accepted)
VALUES
    (1, 34, 'Female', '9999999999', 'Chennai', 'No known chronic skin condition', TRUE);

INSERT INTO cases (patient_id, symptoms, lesion_duration, itching, bleeding, family_history, status)
VALUES
    (1, 'Dark asymmetrical mole with mild itching', '3 months', TRUE, FALSE, TRUE, 'submitted');
