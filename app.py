import pickle
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS  # Import CORS

app = Flask(__name__)

CORS(app)

# Load model (unchanged)
def predict_condition(scores):
    with open('model/mental_health_state_model.pickle', 'rb') as file:
        model = pickle.load(file)
    return model.predict([scores])[0]

# Simplified scoring (2 questions per condition)
SCORING_RULES = {
    "phq9": lambda q1, q2: q1 * 3 + q2 * 3,  # Max 18 (close to PHQ-9 range)
    "gad7": lambda q1, q2: q1 * 3 + q2 * 3,  # Max 18 (close to GAD-7 range)
    "pcl5": lambda q1, q2: q1 * 10 + q2 * 10, # Max 40 (close to PCL-5 range)
    "cssrs": lambda q1, q2: q1 + q2,          # Max 8
    "audit": lambda q1, q2: q1 + q2           # Max 8
}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        data = request.get_json()
        
        # Calculate scaled scores (2 questions per condition)
        scores = [
            SCORING_RULES["phq9"](int(data['phq1']), int(data['phq2'])),
            SCORING_RULES["gad7"](int(data['gad1']), int(data['gad2'])),
            SCORING_RULES["pcl5"](int(data['pcl1']), int(data['pcl2'])),
            SCORING_RULES["cssrs"](int(data['cssrs1']), int(data['cssrs2'])),
            SCORING_RULES["audit"](int(data['audit1']), int(data['audit2']))
        ]
        
        condition = predict_condition(scores)
        return jsonify({"condition": condition})
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)