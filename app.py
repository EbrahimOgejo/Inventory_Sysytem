from flask import Flask, jsonify, request
from models import inventory
from services import fetch_product_by_barcode

app = Flask(__name__)

@app.route('/')
def home():
    return {"message": "Inventory API is running"}

@app.route('/inventory', methods=['GET'])
def get_inventory():
    return jsonify(inventory)

@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item)

@app.route('/inventory', methods=['POST'])
def add_item():
    data = request.get_json()

    new_item = {
        "id": len(inventory) + 1,
        "product_name": data.get("product_name"),
        "brand": data.get("brand"),
        "price": data.get("price"),
        "stock": data.get("stock"),
        "ingredients": data.get("ingredients")
    }

    inventory.append(new_item)
    return jsonify(new_item), 201

@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_item(item_id):
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json()

    item.update({
        "price": data.get("price", item["price"]),
        "stock": data.get("stock", item["stock"])
    })

    return jsonify(item)

@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    global inventory
    inventory = [i for i in inventory if i["id"] != item_id]
    return jsonify({"message": "Item deleted"})

@app.route('/external/<barcode>', methods=['GET'])
def get_external_product(barcode):
    product = fetch_product_by_barcode(barcode)

    if not product:
        return jsonify({"error": "Product not found"}), 404

    return jsonify(product)

if __name__ == '__main__':
    app.run(debug=True)
