# database_setup.py
import sqlite3
import random
from datetime import datetime, timedelta

DB_PATH = "SR_database.db"

def create_tables():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Drop if exists
    tables = ["s_studysite", "s_clinicalevent", "s_restrictclass", "u_studysampletype", "department"]
    for table in tables:
        cur.execute(f"DROP TABLE IF EXISTS {table}")

    # Create tables
    cur.execute("""
        CREATE TABLE s_studysite (
            s_studysiteid INTEGER PRIMARY KEY,
            sstudyid TEXT,
            studysitedesc TEXT,
            u_ctmssitestatus TEXT,
            u_ctmscountrycode TEXT,
            createdt TEXT,
            moddt TEXT,
            activeflag TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE s_clinicalevent (
            s_clinicaleventid INTEGER PRIMARY KEY,
            sstudyid TEXT,
            clinicaleventdesc TEXT,
            u_timepoint TEXT,
            usersequence INTEGER,
            createdt TEXT,
            moddt TEXT,
            activeflag TEXT,
            auditsequence INTEGER
        )
    """)

    cur.execute("""
        CREATE TABLE s_restrictclass (
            s_restrictclassid INTEGER PRIMARY KEY,
            sstudyid TEXT,
            restrictclassdesc TEXT,
            createdt TEXT,
            moddt TEXT,
            activeflag TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE u_studysampletype (
            s_studyid TEXT,
            sampletype TEXT,
            createdt TEXT,
            moddt TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE department (
            departmentid INTEGER PRIMARY KEY,
            departmentdesc TEXT,
            createdt TEXT,
            moddt TEXT,
            activeflag TEXT
        )
    """)

    conn.commit()
    conn.close()

def insert_sample_data():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    now = datetime.now()

    # s_studysite
    for i in range(1, 11):
        cur.execute("""
            INSERT INTO s_studysite VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            i, f"STUDY{i}", f"Site {i}", "Active", "US",
            (now - timedelta(days=i)).isoformat(),
            now.isoformat(), "Y"
        ))

    # s_clinicalevent
    for i in range(1, 11):
        cur.execute("""
            INSERT INTO s_clinicalevent VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            i, f"STUDY{i}", f"Visit {i}", f"T{i}", i,
            (now - timedelta(days=i)).isoformat(),
            now.isoformat(), "Y", i
        ))

    # s_restrictclass
    for i in range(1, 11):
        cur.execute("""
            INSERT INTO s_restrictclass VALUES (?, ?, ?, ?, ?, ?)
        """, (
            i, f"STUDY{i}", f"Intended Use {i}",
            (now - timedelta(days=i)).isoformat(),
            now.isoformat(), "Y"
        ))

    # u_studysampletype
    for i in range(1, 11):
        cur.execute("""
            INSERT INTO u_studysampletype VALUES (?, ?, ?, ?)
        """, (
            f"STUDY{i}", f"SampleType{i}",
            (now - timedelta(days=i)).isoformat(),
            now.isoformat()
        ))

    # department
    for i in range(1, 11):
        cur.execute("""
            INSERT INTO department VALUES (?, ?, ?, ?, ?)
        """, (
            i, f"Department {i}",
            (now - timedelta(days=i)).isoformat(),
            now.isoformat(), "Y"
        ))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    insert_sample_data()
    print(f"Database created at {DB_PATH} with sample data.")
