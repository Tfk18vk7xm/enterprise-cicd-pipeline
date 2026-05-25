from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/health')
def health():
    return jsonify({"status": "UP"})

@app.route('/users')
def users():
    return jsonify({
        "users": ["Maria", "John", "Alex"]
    })

@app.route('/orders')
def orders():
    return jsonify({
        "orders": 15
    })

@app.route('/metrics')
def metrics():
    return jsonify({
        "cpu_usage": "45%",
        "memory_usage": "60%"
    })

if __name__ == '__main__':
    app.run(debug=True)