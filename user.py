import database
import admin
def main_page(user_id):
    while True:

        option = int(input('''-----------USER ACCESS--------------
Enter 1 to display products
Enter 2 to display your cart details
Enter 3 to add a product to your cart
Enter 4 to remove product from your cart
Enter 5 to home page

Enter the Option:'''))
        print()

        if option == 1:
            admin.display_products()

        elif option == 2:
            database.display_user_cart(user_id)

        elif option == 3:
            database.add_prod_user(user_id)

        elif option == 4:
            database.remove_prod_user(user_id)
        elif option == 5:
            print('----------HOME PAGE----------')
            return
        else:
            print('Invalid option! Please choose again')
            print()

# main_page(2)