import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

conn = sqlite3.connect(':memory:', check_same_thread=False)
cursor = conn.cursor()

cursor.execute("CREATE TABLE products (name TEXT, category TEXT, released INTEGER)")
cursor.execute("INSERT INTO products VALUES ('WATCH', 'GADGET', 1), ('SMART GLASSES', 'HIGHGADGET', 0)")
conn.commit()

@app.route('/vulnerable')
def vulnerable():
    category = request.args.get('category', '')
    c = conn.cursor()
    query = f"SELECT name FROM products WHERE category = '{category}' AND released = 1"
    try:
        c.execute(query)
        rows = c.fetchall()
        return jsonify({"query": query, "results": rows})
    except sqlite3.Error as e:
        return jsonify({"query": query, "error": str(e)}), 400

@app.route('/secure')
def secure():
    category = request.args.get('category', '')
    c = conn.cursor()
    query = "SELECT name FROM products WHERE category = ? AND released = 1"
    c.execute(query, (category,))
    rows = c.fetchall()
    return jsonify({"query": query, "results": rows})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
