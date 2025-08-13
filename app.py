from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import math

app = Flask(__name__)
CORS(app)

# ✅ Prediction Logic
def predict_urination_time(age, gender, calories, water, weight, height, diabetes, climate):
    if gender == 'male':
        urination_time = (water * 0.8) + (calories * 0.01) - (age * 0.05)
    else:
        urination_time = (water * 0.7) + (calories * 0.01) - (age * 0.03)

    if diabetes == 'yes':
        urination_time += 1

    if climate.lower() == 'hot':
        urination_time -= 0.5

    urination_time = max(0, urination_time)
    return round(urination_time, 2)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        age = int(data['age'])
        gender = data['gender']
        calories = float(data['calories'])
        water = float(data['water'])
        weight = float(data['weight'])
        height = float(data['height'])
        diabetes = data['diabetes']
        climate = data['climate']

        urination_time = predict_urination_time(age, gender, calories, water, weight, height, diabetes, climate)

        return jsonify({
            'urination_time': f'{urination_time} hours'
        })

    except Exception as e:
        print("Error:", e)
        return jsonify({'error': 'Something went wrong. Please check your input.'}), 500

if __name__ == '__main__':
    app.run(debug=True)
