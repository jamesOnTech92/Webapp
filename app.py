from flask import Flask, request, jsonify, send_from_directory
import sqlite3

app = Flask(__name__, static_url_path='', static_folder='static')

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/links', methods=['GET', 'POST', 'DELETE'])
def manage_links():
    conn = sqlite3.connect('links.db')
    cursor = conn.cursor()

    if request.method == 'GET':
        cursor.execute('SELECT * FROM links')
        links = [{'id': row[0], 'title': row[1], 'url': row[2]} for row in cursor.fetchall()]
        conn.close()
        return jsonify(links)

    elif request.method == 'POST':
        data = request.json
        title = data.get('title')
        url = data.get('url')
        if not title or not url:
            return jsonify({'error': 'Title and URL are required'}), 400
        cursor.execute('INSERT INTO links (title, url) VALUES (?, ?)', (title, url))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Link added successfully'}), 201

    elif request.method == 'DELETE':
        link_id = request.args.get('id')
        if not link_id:
            return jsonify({'error': 'ID is required'}), 400
        cursor.execute('DELETE FROM links WHERE id = ?', (link_id,))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Link deleted successfully'}), 200

if __name__ == '__main__':
    app.run(debug=True)