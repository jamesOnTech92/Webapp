from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Integer, String

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///links.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Link(db.Model):
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    url = Column(String(400), nullable=False)

def init_db():
    with app.app_context():
        db.create_all()

@app.route('/api/links', methods=['GET'])
def get_links():
    links = Link.query.all()
    result = [{"id": link.id, "title": link.title, "url": link.url} for link in links]
    return jsonify(result)

@app.route('/api/links', methods=['POST'])
def add_link():
    data = request.json
    title = data.get('title')
    url = data.get('url')

    if not title or not url:
        return jsonify({"error": "Title and URL are required."}), 400

    new_link = Link(title=title, url=url)
    db.session.add(new_link)
    db.session.commit()
    return jsonify({"id": new_link.id, "title": new_link.title, "url": new_link.url}), 201

@app.route('/api/links/<int:id>', methods=['DELETE'])
def delete_link(id):
    link = Link.query.get(id)

    if not link:
        return jsonify({"error": "Link not found."}), 404

    db.session.delete(link)
    db.session.commit()
    return jsonify({"message": "Link deleted."}), 200

if __name__ == '__main__':
    init_db()
    app.run(debug=True)