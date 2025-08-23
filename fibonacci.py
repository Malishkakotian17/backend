from flask import Flask, jsonify

app = Flask(__name__)

00.@app.route('/')
def fibonacci():
    fib = [0, 1]
    for _ in range(8):
        fib.append(fib[-1] + fib[-2])
    return jsonify(fib)

if __name__ == '__main__':
    app.run(debug=True)

