from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = 'linkboard.db'

def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS links (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        url TEXT NOT NULL)''')
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return 'LinkBoard is running!'

@app.route('/api/links', methods=['GET'])
def get_links():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM links')
    links = [dict(id=row[0], title=row[1], url=row[2]) for row in cursor.fetchall()]
    conn.close()
    return jsonify(links)

@app.route('/api/links', methods=['POST'])
def add_link():
    data = request.json
    title = data.get('title')
    url = data.get('url')
    if not title or not url:
        return jsonify({'error': 'Title and URL are required.'}), 400
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO links (title, url) VALUES (?, ?)', (title, url))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Link added successfully.'}), 201

@app.route('/api/links/<int:id>', methods=['DELETE'])
def delete_link(id):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM links WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Link deleted successfully.'}), 200

if __name__ == '__main__':
    init_db()
    app.run(debug=True)