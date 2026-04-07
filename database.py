import sqlite3
from datetime import datetime

import os

def get_connection():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect("data/jobs.db")
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS applications (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       company TEXT NOT NULL,
                       position TEXT NOT NULL,
                       status TEXT NOT NULL,
                       date_applied TEXT NOT NULL,
                       notes TEXT
                   )
                   """)
    conn.commit()
    conn.close()
    
def add_job(company, position, status, notes=""):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
                    INSERT INTO applications (company, position, status, date_applied, notes)
                    VALUES (?, ?, ?, ?, ?)
                    """, (company, position, status, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), notes))
    conn.commit()
    conn.close()
    
def get_all_jobs():
    conn = get_connection()
    cursor  = conn.cursor()
    
    cursor.execute("SELECT * FROM applications")
    jobs = cursor.fetchall()
    
    conn.close()
    return jobs
    
def delete_job(job_ID):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM applications WHERE id=?", (job_ID,))
    
    conn.commit()
    conn.close()
    
def update_status(job_ID, new_status):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("UPDATE applications SET status = ? WHERE id = ?", (new_status, job_ID))
    
    conn.commit()
    conn.close()
        
if __name__ == "__main__":
    init_db()
    