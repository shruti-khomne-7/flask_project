from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime 

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///todo.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    task = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"{self.sno} - {self.task}"

@app.route("/", methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        print(request.form['task'])
    todo = Todo(task = "First Todo", desc="Start investing in stockmarket")
    db.session.add(todo)
    db.session.commit()
    allTodo = Todo.query.all()  # Use the correct model name: Todo
    return render_template('index.html', allTodo=allTodo)


@app.route("/about")
def about():
    return "this is the about page"

@app.route("/contact")
def contact():
    return "this is the contact us page"

@app.route("/show")
def products():
    allTodo = Todo.query.all()
    print(allTodo)
    return 'this is products page'

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
