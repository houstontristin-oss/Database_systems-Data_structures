DROP TABLE IF EXISTS Attendance;
DROP TABLE IF EXISTS Payment;
DROP TABLE IF EXISTS ClassSession;
DROP TABLE IF EXISTS Class;
DROP TABLE IF EXISTS NonMember;
DROP TABLE IF EXISTS Member;
DROP TABLE IF EXISTS Staff;

CREATE TABLE Staff (
  staff_id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  role TEXT CHECK(role IN ('Trainer','Instructor','FrontDesk','Manager')) DEFAULT 'Trainer'
);

CREATE TABLE Class (
  class_id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  description TEXT
);

CREATE TABLE Member (
  member_id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  email TEXT UNIQUE NOT NULL,
  phone TEXT,
  join_date TEXT NOT NULL,
  membership_type TEXT CHECK(membership_type IN ('monthly','annual','student','trial')) DEFAULT 'monthly',
  active INTEGER CHECK(active IN (0,1)) DEFAULT 1
);

CREATE TABLE NonMember (
  non_member_id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  email TEXT UNIQUE,
  phone TEXT,
  visit_count INTEGER DEFAULT 0
);

CREATE TABLE ClassSession (
  session_id INTEGER PRIMARY KEY AUTOINCREMENT,
  class_id INTEGER NOT NULL,
  instructor_id INTEGER NOT NULL,
  date TEXT NOT NULL,
  start_time TEXT NOT NULL,
  capacity INTEGER NOT NULL DEFAULT 20,
  FOREIGN KEY (class_id) REFERENCES Class(class_id) ON DELETE CASCADE,
  FOREIGN KEY (instructor_id) REFERENCES Staff(staff_id) ON DELETE SET NULL
);

CREATE TABLE Attendance (
  attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
  session_id INTEGER NOT NULL,
  member_id INTEGER,
  non_member_id INTEGER,
  status TEXT CHECK(status IN ('attended','no-show','cancelled')) DEFAULT 'attended',
  checkin_time TEXT,
  FOREIGN KEY (session_id) REFERENCES ClassSession(session_id) ON DELETE CASCADE,
  FOREIGN KEY (member_id) REFERENCES Member(member_id) ON DELETE SET NULL,
  FOREIGN KEY (non_member_id) REFERENCES NonMember(non_member_id) ON DELETE SET NULL,
  CHECK (
    (member_id IS NOT NULL AND non_member_id IS NULL) OR
    (member_id IS NULL AND non_member_id IS NOT NULL)
  )
);

CREATE TABLE Payment (
  payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
  member_id INTEGER NOT NULL,
  amount REAL NOT NULL CHECK(amount >= 0),
  date TEXT NOT NULL,
  method TEXT CHECK(method IN ('card','cash','check','online')) DEFAULT 'card',
  FOREIGN KEY (member_id) REFERENCES Member(member_id) ON DELETE CASCADE
);
