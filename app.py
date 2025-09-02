from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/expenses')
def get_expenses():
    return jsonify({"expenses": []})

if __name__ == '__main__':
    app.run(debug=True)
