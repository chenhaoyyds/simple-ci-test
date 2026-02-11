from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

@app.route('/')
def hello():
    hostname = socket.gethostname()
    version = os.getenv('APP_VERSION', '1.0.0')
    return jsonify({
        'message': 'Hello from CICD测试应用!',
        'hostname': hostname,
        'version': version,
        'status': 'running',
        'timestamp': '2024-01-01T00:00:00Z'  # 实际使用时可以用datetime.now()
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)