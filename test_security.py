import os
import subprocess
import sqlite3
import pickle

# Hardcoded AWS credentials
aws_access_key_id = "AKIAIOSFODNN7EXAMPLE"
aws_secret_access_key = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

def process_user_command(cmd):
    # Command injection via subprocess
    result = subprocess.call(f"ls {cmd}", shell=True)
    return result

def fetch_user(username):
    # SQL injection vulnerability
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchall()

def load_data(file_path):
    # Insecure deserialization
    with open(file_path, 'rb') as f:
        data = pickle.load(f)
    return data

def get_file_content(filename):
    # Path traversal vulnerability
    with open('/var/data/' + filename, 'r') as f:
        return f.read()
