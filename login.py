import mysql.connector as ms
import subprocess
import sys
import os

db = ms.connect(host="localhost", user="root", password="2411")

cursor = db.cursor()

cursor.execute("create database if not exists authd")
cursor.execute("use authd")

def add_user():
    print("ADDING USER")
    username = input("enter username: ")
    password = input("enter password: ")
    cursor.execute('create table if not exists users(username varchar(30), password varchar(30))')
    cursor.execute('insert into users(username, password) values(%s,%s)', (username, password))
    db.commit()
    print("User added successfully")

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    cursor.execute("select * from users where username=%s and password=%s",(username, password))
    result=cursor.fetchone()
    if not result:
        print("Wrong password or username.")
        sys.exit()

    print("Access granted. You may open server.py now.")

    os.system("python -m idlelib server.py")
    
ch = input("1 - New User\n2- Login\n")

if ch == '1':
    add_user()

elif ch =='2':
    login()



