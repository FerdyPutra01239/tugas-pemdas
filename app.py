
from flask import Flask, jsonify

# Membuat aplikasi Flask
app = Flask(__name__)

# Data sensor kelembapan
sensor_data = [
    {"id": 1, "kelembapan": 65},
    {"id": 2, "kelembapan": 70},
    {"id": 3, "kelembapan": 55},
    {"id": 4, "kelembapan": 80},
    {"id": 5, "kelembapan": 75}
]

# Endpoint GET /sensor
@app.route('/sensor1', methods=['GET'])
def get_sensor():
    return jsonify(sensor_data)

# Menjalankan server Flask
if __name__ == '__main__':
    app.run(debug=True)
