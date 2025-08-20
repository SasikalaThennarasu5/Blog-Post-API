from flask import Flask, request, render_template
from flask_restful import Api, Resource
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
api = Api(app)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(100), nullable=False)

with app.app_context():
    db.create_all()

class PostResource(Resource):
    def get(self, id=None):
        if id:
            item = Post.query.get(id)
            if not item:
                return {"message": "Post not found"}, 404
            return {"id": item.id, "title": item.title, "content": item.content, "author": item.author}
        items = Post.query.all()
        return [{"id": i.id, "title": i.title, "content": i.content, "author": i.author} for i in items]

    def post(self):
        data = request.get_json()
        item = Post(title=data["title"], content=data["content"], author=data["author"])
        db.session.add(item)
        db.session.commit()
        return {"message": "Post created"}, 201

    def put(self, id):
        item = Post.query.get(id)
        if not item:
            return {"message": "Post not found"}, 404
        data = request.get_json()
        if "title" in data:
            item.title = data["title"]
        if "content" in data:
            item.content = data["content"]
        if "author" in data:
            item.author = data["author"]
        db.session.commit()
        return {"message": "Post updated"}

    def delete(self, id):
        item = Post.query.get(id)
        if not item:
            return {"message": "Post not found"}, 404
        db.session.delete(item)
        db.session.commit()
        return {"message": "Post deleted"}

api.add_resource(PostResource, '/api/posts', '/api/posts/<int:id>')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
