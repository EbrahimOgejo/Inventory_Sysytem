import requests

BASE_URL = "http://127.0.0.1:5000"

def menu():
    print("\nInventory CLI")
    print("1. View Inventory")
    print("2. Add Item")
    print("3. Update Item")
    print("4. Delete Item")
    print("5. Fetch Product from API")
    print("6. Exit")

def run():
    while True:
        menu()
        choice = input("Choose an option: ")

        if choice == "1":
            res = requests.get(f"{BASE_URL}/inventory")
            print(res.json())

        elif choice == "2":
            name = input("Product name: ")
            brand = input("Brand: ")
            price = float(input("Price: "))
            stock = int(input("Stock: "))

            data = {
                "product_name": name,
                "brand": brand,
                "price": price,
                "stock": stock,
                "ingredients": ""
            }

            res = requests.post(f"{BASE_URL}/inventory", json=data)
            print(res.json())

        elif choice == "3":
            item_id = int(input("Item ID: "))
            price = float(input("New price: "))
            stock = int(input("New stock: "))

            res = requests.patch(
                f"{BASE_URL}/inventory/{item_id}",
                json={"price": price, "stock": stock}
            )
            print(res.json())

        elif choice == "4":
            item_id = int(input("Item ID: "))
            res = requests.delete(f"{BASE_URL}/inventory/{item_id}")
            print(res.json())

        elif choice == "5":
            barcode = input("Enter barcode: ")
            res = requests.get(f"{BASE_URL}/external/{barcode}")
            print(res.json())

        elif choice == "6":
            break

if __name__ == "__main__":
    run()
