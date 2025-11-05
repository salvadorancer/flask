from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({"message":"it works! Student XXXX"})

if __name__ == "__main__":
    app.run(threaded=True, host='10.14.255.41', port=3000)