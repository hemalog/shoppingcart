import database

def main_page():
    while True:
        print("--------------------------------------------")
        option = int(input('''ADMIN ACCESS
--------------------------------------------    
Enter 1 to display products
Enter 2 to add new product into shop
Enter 3 to increase quantity of the product
Enter 4 to reduce quantity of the product
Enter 5 to remove the product
Enter 6 to change price of the product
Enter 7 to home page

Enter the Option:'''))
        print()

        if option == 1:
            display_products()

        elif option == 2:
            add_product()

        elif option == 3:
            add_quantity()

        elif option == 4:
            reduce_quantity()

        elif option == 5:
            remove_product()

        elif option == 6:
            change_price()

        elif option == 7:
            print('----------HOME PAGE----------')
            return
        else:
            print('Invalid option! Please choose again')
            print()

def display_products():
    print('Products available in the shop are:')
    print('---------------------------------------------------')
    print('PRODUCT', 'QUANTITY', 'PRICE', sep='\t\t')
    print('---------------------------------------------------')
    for product in database.read_all_products():
        print(product[1], product[2], product[3], sep='\t\t')
    print()


def add_product():
    product_name = input('Enter the product name:')
    if database.check_product_name(product_name):
        quantity = int(input('Enter the Quantity:'))
        price = float(input('Enter the Price:'))
        database.insert_product(product_name, quantity, price)
        print('Product added successfully')
        print()

    else:
        print("Product exist already in the shop! Can't add!")
        print()



def add_quantity():
    product_name = input('Enter the product name:')
    if not database.check_product_name(product_name):
        quantity = int(input('Enter the Quantity to be add:'))
        database.add_product_quantity(product_name, quantity)
        print('Product added successfully!')
        print()

    else:
        print("Unavailable product! Can't increase the quantity!")
        print()


def reduce_quantity():
    product_name = input('Enter the product name:')
    if not database.check_product_name(product_name):
        quantity = int(input('Enter the Quantity to be remove:'))
        if database.check_quantity(product_name, quantity):
            database.reduce_product_quantity(product_name, quantity)
            print('Product reduced successfully!')
            print()
        else:
            print("Exceeding the quantity present in the shop! Can't reduce the quantity")
            print()
    else:
        print("This product is not present in the shop! Can't remove quantity!")
        print()

        
def remove_product():
    product_name = input('Enter the product name:')
    if not database.check_product_name(product_name):  # because function returns False if product is present
        database.delete_product(product_name)
        print('Product Removed successfully!')
        print()

    else:
        print("This product is not present in the shop! Can't remove!")
        print()


def change_price():
    product_name = input('Enter the product name:')
    if not database.check_product_name(product_name):
        price = float(input('Enter the New Price of the Product:'))
        database.update_price(product_name, price)
        print('Price updated successfully!')
        print()
    else:
        print("This product is not present in the shop! Can't change Price of the Product!")
        print()



main_page() # for checking admin page alone