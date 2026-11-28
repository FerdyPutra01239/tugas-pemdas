
from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Data simulasi sensor
sensor_data = [
    {"id": 1, "kelembapan": 65},
    {"id": 2, "kelembapan": 70},
    {"id": 3, "kelembapan": 55},
    {"id": 4, "kelembapan": 80},
    {"id": 5, "kelembapan": 75}
]


# Halaman utama dashboard
@app.route('/')
def dashboard():

    total_sensor = len(sensor_data)

    total_kelembapan = sum(
        sensor["kelembapan"] for sensor in sensor_data
    )

    rata_rata = round(total_kelembapan / total_sensor, 1)

    return render_template(
        'index.html',
        sensor_data=sensor_data,
        rata_rata=rata_rata
    )


# API untuk mengambil data sensor
@app.route('/sensor', methods=['GET'])
def get_sensor():

    print("Data sensor berhasil diminta:")
    print(sensor_data)

    return jsonify(sensor_data)


if __name__ == '__main__':
    app.run(debug=True)
