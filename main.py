import sqlite3

database = "db.sqlite"

conn = sqlite3.connect(database)

print("database connected successfully")

conn.execute('''
CREATE TABLE IF NOT EXISTS COURSES(
CourseName TEXT,
Instructor TEXT,
Credits INTEGER,
Department TEXT);
''')
print("table created successfully.")

conn.execute('''
INSERT INTO COURSES(CourseName, Instructor, Credits, Department) VALUES
             ("Mathematics", "Dr. Allen", 4, "Science");
''')
conn.commit()
print("records added successfully")

import pandas as pd
tables = pd.read_sql('''
select * from sqlite_master where type = "table";
''', conn)
print(tables)

courses = pd.read_sql('''
select * from COURSES;
''', conn)
print(courses)

total_courses = pd.read_sql('''
select count(*) as Total_Courses from COURSES;
''', conn)
print(total_courses)

high_credit = pd.read_sql('''
select CourseName, Credits from COURSES where Credits > 3;
''', conn)
print(high_credit)
