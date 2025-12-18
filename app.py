from flask import Flask, render_template, request, redirect



app = Flask(__name__)


import sqlite3

def get_questions(level):
    conn = sqlite3.connect("quiz.db")  
    cursor = conn.cursor()             
    cursor.execute("SELECT * FROM questions WHERE level = ?", (level,))  
    data = cursor.fetchall()           
    conn.close()                       
    return data                         


@app.route("/")
def home():

    return render_template("home.html")

@app.route("/level")
def level():

    return render_template("level.html")
 
@app.route("/questions_easy")
def questions_easy():
    questions = get_questions("easy")
    return render_template("questions_easy.html",questions=questions) 


@app.route("/questions_medium")
def questions_medium():
    questions = get_questions("medium")
    return render_template("questions_medium.html",questions=questions)


@app.route("/questions_hard")
def questions_hard():
    questions = get_questions("hard")
    return render_template("questions_hard.html",questions=questions)



