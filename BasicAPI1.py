from flask import Flask, jsonify, request

# creating a Flask app
app = Flask(__name__)

# In-memory "database"
data_store = []


# Helper function to find item by id
def find_item(task_id):
    return next((item for item in data_store if item["task_id"] == task_id), None)



## basic get function

@app.route('/', methods = ['GET'])
def home():
    if(request.method == 'GET'):

        data = "hello world"
        return jsonify({'data': data})


@app.route('/home/<int:num>', methods = ['GET'])
def disp(num):

    return jsonify({'data': num**2})

## Get function will return entire data store data - Read
@app.route('/tasks', methods = ['GET'])
def get_tasks():
    return jsonify({
        "status": "success",
        "data": data_store
    }), 200

## Put function - Create


@app.route('/tasks', methods=['POST'])
def add_tasks():
    print("coming here in Post")
    item = request.get_json()  # Expecting JSON input
    if not item or "task_id" not in item:
        return jsonify({"status": "error", "message": "Invalid input"}), 400
    
    data_store.append(item)
    return jsonify({
        "status": "success",
        "message": "Tasks added",
        "data": item
    }), 201

# PUT (Update entire item)
@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_item(task_id):
    print("inside put")
    item = find_item(task_id)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    
    updated_data = request.get_json()
    if not updated_data or "task_id" not in updated_data or "name" not in updated_data:
        return jsonify({"error": "Invalid input"}), 400
    
    item.update(updated_data)
    return jsonify(item), 200

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_item(task_id):
    print("inside delete")
    item = find_item(task_id)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    
    data_store.remove(item)
    return jsonify({"message": "Item deleted"}), 200


# GET single item by id
@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_item(task_id):
    item = find_item(task_id)
    if item:
        return jsonify(item), 200
    return jsonify({"error": "Item not found"}), 404


## checking Health
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


# driver function
if __name__ == '__main__':

    app.run(debug = True)
