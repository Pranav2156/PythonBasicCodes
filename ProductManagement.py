class Product:
    def __init__(self, Product_Id, Name, price, quantity):
        self.Product_Id = Product_Id
        self.Name = Name
        self.price = price
        self.quantity = quantity

    def display(self):
        print("Product_Id:", self.Product_Id)
        print("Product Name:", self.Name)
        print("Price is:", self.price)
        print("Quantity is:", self.quantity)


class ProductManagementSystem:
    def __init__(self):
        self.product_list = [
            Product(101, "Laptop", 55000, 10),
            Product(102, "Smartphone", 25000, 15),
            Product(103, "Headphones", 2000, 20),
            Product(104, "Keyboard", 1500, 12),
            Product(105, "Mouse", 800, 25)
        ]

    def addProduct(self, Product_Id, Name, price, quantity):
        if self.find(Product_Id):
            print("Product ID already exists!")
            return

        product = Product(Product_Id, Name, price, quantity)
        self.product_list.append(product)
        print("Product Added Successfully")

    def display_Prod(self):
        if not self.product_list:
            print("No Product Found")
            return

        for product in self.product_list:
            product.display()
            print("--------------------")

    def find(self, product_id):
        for product in self.product_list:
            if product.Product_Id == product_id:
                return product

        return None

    def remove(self, product_id):
        product = self.find(product_id)

        if product:
            self.product_list.remove(product)
            print("Product Removed Successfully")
        else:
            print("Product Not Found")

    def buyProduct(self, product_id, buy_quantity):
        product = self.find(product_id)

        if product:
            if buy_quantity <= 0:
                print("Invalid quantity!")
            elif product.quantity >= buy_quantity:
                product.quantity -= buy_quantity
                print("Product Purchased Successfully!")
                print("Total Price:", product.price * buy_quantity)
                print("Remaining Stock:", product.quantity)
            else:
                print("Insufficient Stock!")
                print("Available Quantity:", product.quantity)
        else:
            print("Product Not Found!")


def main():
    p1 = ProductManagementSystem()

    while True:
        print("\n===== Product Management System =====")
        print("1. Add Product")
        print("2. Find Product")
        print("3. Buy Product")
        print("4. Display All Products")
        print("5. Remove Product")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                ID = int(input("Enter ID of product: "))
                name = input("Enter name of Product: ")
                price = int(input("Enter Price of Product: "))
                quantity = int(input("Enter Quantity of Product: "))

                p1.addProduct(ID, name, price, quantity)

            elif choice == 2:
                ID = int(input("Enter Product ID to find: "))

                product = p1.find(ID)

                if product:
                    product.display()
                else:
                    print("Product Not Found!")

            elif choice == 3:
                ID = int(input("Enter Product ID to buy: "))
                quantity = int(input("Enter Quantity to buy: "))

                p1.buyProduct(ID, quantity)

            elif choice == 4:
                p1.display_Prod()

            elif choice == 5:
                ID = int(input("Enter Product ID to remove: "))
                p1.remove(ID)

            elif choice == 6:
                print("Exiting Program...")
                break

            else:
                print("Invalid Choice!")

        except ValueError:
            print("Invalid Input! Please enter a valid number.")

        except Exception as e:
            print("An unexpected error occurred:", e)


main()
