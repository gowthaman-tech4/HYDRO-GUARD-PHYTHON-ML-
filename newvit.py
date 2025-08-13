from flask import Flask, request, jsonify
from flask_cors import CORS
import math

app = Flask(__name__)
CORS(app)

# ✅ Prediction Logic (Using a Simple Formula - You can customize it)
def predict_urination_time(age, gender, calories, water, weight, height, diabetes, climate):
    # ✅ Example pattern logic (customize as per your model)
    if gender == 'male':
        urination_time = (water * 0.8) + (calories * 0.01) - (age * 0.05)
    else:
        urination_time = (water * 0.7) + (calories * 0.01) - (age * 0.03)

    if diabetes == 'yes':
        urination_time += 1

    if climate.lower() == 'hot':
        urination_time -= 0.5

    # ✅ Avoid negative urination time
    urination_time = max(0, urination_time)

    return round(urination_time, 2)


@app.route('/predict', methods=['POST'])
def predict():
    try:
        # ✅ Get data from frontend
        data = request.get_json()

        age = int(data['age'])
        gender = data['gender']
        calories = float(data['calories'])
        water = float(data['water'])
        weight = float(data['weight'])
        height = float(data['height'])
        diabetes = data['diabetes']
        climate = data['climate']

        # ✅ Call the prediction function
        urination_time = predict_urination_time(age, gender, calories, water, weight, height, diabetes, climate)

        # ✅ Return the result
        return jsonify({
            'urination_time': f'{urination_time} hours'
        })

    except Exception as e:
        print("Error:", e)
        return jsonify({
            'error': 'Something went wrong. Please check your input.'
        }), 500


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
