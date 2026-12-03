
CREATE TABLE IF NOT EXISTS classes (
    class_id VARCHAR(7) PRIMARY KEY,
    class_name VARCHAR(10) UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS subjects (
    subject_id SERIAL PRIMARY KEY,
    subject_name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS timetable (
    timetable_id SERIAL PRIMARY KEY,
    subject_id INT NOT NULL REFERENCES subjects(subject_id) ON DELETE CASCADE,
    class_id VARCHAR(7) NOT NULL REFERENCES classes(class_id) ON DELETE CASCADE,
    day_of_week VARCHAR(10) CHECK (day_of_week IN ('Monday','Tuesday','Wednesday','Thursday','Friday'))
);

CREATE TABLE IF NOT EXISTS parents (
    parent_id SERIAL PRIMARY KEY,
    parent_name VARCHAR(50) NOT NULL,
    parent_surname VARCHAR(50) NOT NULL,
    primary_cellphone VARCHAR(10) NOT NULL,
    alternate_cellphone VARCHAR(10),
    address VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS students (
    student_id SERIAL PRIMARY KEY,
    student_name VARCHAR(50) NOT NULL,
    student_surname VARCHAR(50) NOT NULL,
    class_id VARCHAR(7) NOT NULL REFERENCES classes(class_id),
    parent_id INT NOT NULL REFERENCES parents(parent_id)
);

CREATE TABLE IF NOT EXISTS attendance (
    attendance_id SERIAL PRIMARY KEY,
    student_id INT NOT NULL REFERENCES students(student_id),
    subject_id INT NOT NULL REFERENCES subjects(subject_id),
    status VARCHAR(7) NOT NULL CHECK (status IN ('Present', 'Absent')),
    attendance_date DATE NOT NULL DEFAULT CURRENT_DATE,
    UNIQUE(student_id, subject_id, attendance_date)
);

CREATE TABLE IF NOT EXISTS assessment_schedule (
    assessment_id SERIAL PRIMARY KEY,
    class_id VARCHAR(7) NOT NULL REFERENCES classes(class_id),
    subject_id INT NOT NULL REFERENCES subjects(subject_id),
    assessment_title VARCHAR(50),
    assessment_type VARCHAR(50) NOT NULL,
    total_marks NUMERIC NOT NULL CHECK (total_marks > 0),
    assessment_date DATE NOT NULL
);

CREATE TABLE IF NOT EXISTS assessment_results (
    result_id SERIAL PRIMARY KEY,
    student_id INT NOT NULL REFERENCES students(student_id),
    assessment_id INT NOT NULL REFERENCES assessment_schedule(assessment_id) ON DELETE CASCADE,
    mark_obtained NUMERIC DEFAULT 0 CHECK (mark_obtained >= 0),
    UNIQUE(student_id, assessment_id)
);