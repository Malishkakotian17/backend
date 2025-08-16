from flask import Flask
app = Flask(__name__)

@app.route("/<int:numbers>")
def prime(numbers):
    primes=""
    for i in range(1, numbers+1):
        primes+=str(i)+"_"
    return primes
    

if __name__ == "__main__":
    app.run(debug=True)

