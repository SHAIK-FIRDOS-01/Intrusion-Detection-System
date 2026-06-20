from flask import Flask, request, jsonify
import joblib
import pandas as pd
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Load the trained model
clf = joblib.load('intrusion_detection_model.pkl')

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Intrusion Detection API is running!"})

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json  # Get JSON data from frontend
        packet_size = data.get("packet_size")
        protocol = data.get("protocol")
        src_port = data.get("src_port")
        dst_port = data.get("dst_port")

        # Ensure all required fields are present
        if None in [packet_size, protocol, src_port, dst_port]:
            return jsonify({"error": "Missing input data"}), 400

        # Convert input to DataFrame
        df = pd.DataFrame([[packet_size, protocol, src_port, dst_port]],
                          columns=['packet_size', 'protocol', 'src_port', 'dst_port'])

        df = pd.get_dummies(df)  # Apply one-hot encoding
        prediction = clf.predict(df)

        result = "Normal Traffic" if prediction[0] == 0 else "Denial of Service (DoS)" if prediction[0] == 1 else "SQL Injection Attack"

        return jsonify({"prediction": result})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
