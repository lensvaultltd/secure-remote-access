from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    return jsonify({
        "status": "success",
        "message": "Welcome to the strictly isolated internal vault.",
        "data": "Highly sensitive payroll data..."
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
