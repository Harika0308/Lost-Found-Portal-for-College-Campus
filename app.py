from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("database.db")
    conn.execute("CREATE TABLE IF NOT EXISTS lost(id INTEGER PRIMARY KEY, name TEXT, item TEXT)")
    conn.execute("CREATE TABLE IF NOT EXISTS found(id INTEGER PRIMARY KEY, name TEXT, item TEXT)")
    conn.close()

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/lost', methods=['GET','POST'])
def lost():
    if request.method == 'POST':
        name = request.form['name']
        item = request.form['item']
        conn = sqlite3.connect("database.db")
        conn.execute("INSERT INTO lost(name,item) VALUES(?,?)",(name,item))
        conn.commit()
        conn.close()
        return redirect('/view')
    return render_template("report_lost.html")

@app.route('/found', methods=['GET','POST'])
def found():
    if request.method == 'POST':
        name = request.form['name']
        item = request.form['item']
        conn = sqlite3.connect("database.db")
        conn.execute("INSERT INTO found(name,item) VALUES(?,?)",(name,item))
        conn.commit()
        conn.close()
        return redirect('/view')
    return render_template("report_found.html")

@app.route('/view')
def view():
    conn = sqlite3.connect("database.db")
    lost_items = conn.execute("SELECT * FROM lost").fetchall()
    found_items = conn.execute("SELECT * FROM found").fetchall()
    conn.close()
    return render_template("view_items.html", lost=lost_items, found=found_items)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)