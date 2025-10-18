from flask import Flask,render_template, request
import sqlite3

app = Flask(__name__)

def insert_user(jina,simu):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO users (jina, simu) VALUES (?,?)''',(jina,simu))
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template('home.html')

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        jina = request.form.get("jina","Mgeni")
        simu = request.form.get("simu","Haijulikani")
        return f"Asante {jina}, namba yako ya simu ni {simu}"
    return render_template("register.html")

if __name__ == '__main__':
    app.run(debug=True)