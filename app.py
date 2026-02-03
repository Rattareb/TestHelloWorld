from flask import Flask

app = Flask(__name__)  # Create a flask application

@app.route('/')
def hello():
    return 'Hello, Rasheed!'


if __name__ == "__main__":
    app.run(debug=True)
