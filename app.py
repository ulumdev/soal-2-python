from flask import Flask, request, jsonify

app = Flask(__name__)

def reformat_array(data):
    result = {}
    for item in data:
        category = item["category"]
        sub_category = item["sub_category"]

        # Siapkan level category
        if category not in result:
            result[category] = {}

        # Siapkan level sub_category
        if sub_category not in result[category]:
            result[category][sub_category] = []

        # Simpan data hanya id dan name
        result[category][sub_category].append({
            "id": item["id"],
            "name": item["name"]
        })
    return result

@app.route('/reformat', methods=['POST'])
def reformat_endpoint():
    if request.method != "POST":
        return jsonify({"error": "Only POST method allowed"}), 405

    data = request.get_json()
    if not isinstance(data, list):
        return jsonify({"error": "Input must be a list of dictionaries"}), 400

    formatted = reformat_array(data)
    return jsonify(formatted), 200


if __name__ == '__main__':
    app.run(debug=True)
