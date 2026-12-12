from flask import Flask, abort, render_template

app = Flask(__name__)

BOOKS = [
    {"id": 1, "title": "Clean Code", "author": "Robert C. Martin", "price": 2500},
    {"id": 2, "title": "The Pragmatic Programmer", "author": "Andrew Hunt & David Thomas", "price": 3000},
    {"id": 3, "title": "Designing Data-Intensive Applications", "author": "Martin Kleppmann", "price": 4200},
    {"id": 4, "title": "Cloud Native Patterns", "author": "Cornelia Davis", "price": 3800},
]


@app.route("/")
def index():
    return render_template("index.html", books=BOOKS)


@app.route("/books/<int:book_id>")
def book_detail(book_id):
    book = next((b for b in BOOKS if b["id"] == book_id), None)
    if book is None:
        abort(404)
    return render_template("book.html", book=book)


if __name__ == "__main__":
    app.run(debug=True)
