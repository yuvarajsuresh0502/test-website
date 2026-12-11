import os
import mysql.connector
from flask import Flask, request, render_template_string

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get('MYSQL_HOST', 'db'),
        user=os.environ.get('MYSQL_USER', 'root'),
        password=os.environ.get('MYSQL_PASSWORD', 'rootpass'),
        database=os.environ.get('MYSQL_DB', 'testdb')
    )

@app.route('/', methods=['GET', 'POST'])
def index():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS messages (id INT AUTO_INCREMENT PRIMARY KEY, text VARCHAR(255))")
    
    if request.method == 'POST':
        msg = request.form.get('message')
        if msg:
            cursor.execute("INSERT INTO messages (text) VALUES (%s)", (msg,))
            conn.commit()

    cursor.execute("SELECT text FROM messages")
    messages = cursor.fetchall()
    cursor.close()
    conn.close()

    html = """
    <h2>Two-Tier Flask + MySQL App</h2>
    <form method="POST">
        <input type="text" name="message" placeholder="Enter a message" required>
        <button type="submit">Save</button>
    </form>
    <ul>{% for m in messages %}<li>{{ m[0] }}</li>{% endfor %}</ul>
    """
    return render_template_string(html, messages=messages)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
