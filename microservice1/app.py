from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello():
    return jsonify(message='first service', json_as_ascii=False)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
