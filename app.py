from flask import Flask, request, jsonify
from database import add_link, get_links, delete_link

app = Flask(__name__)

@app.route('/')
def home():
    return 'LinkBoard app is running!'

@app.route('/api/links', methods=['GET'])
def api_get_links():
    links = get_links()
    return jsonify([{'id': link[0], 'title': link[1], 'url': link[2]} for link in links])

@app.route('/api/links', methods=['POST'])
def api_add_link():
    data = request.get_json()
    title = data.get('title')
    url = data.get('url')
    if not title or not url:
        return jsonify({'error': 'Title and URL are required'}), 400
    add_link(title, url)
    return jsonify({'message': 'Link added successfully'}), 201

@app.route('/api/links/<int:link_id>', methods=['DELETE'])
def api_delete_link(link_id):
    delete_link(link_id)
    return jsonify({'message': 'Link deleted successfully'}), 200

@app.route('/api/health', methods=['GET'])
def api_health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(debug=True)