import sqlite3
connection_obj = sqlite3.connect('shop.db')
cursor_obj = connection_obj.cursor()



#? CREATING  SQL  TABLES

#? PRODUCT TABLE
# statement = ''' create table products(id INTEGER PRIMARY KEY AUTOINCREMENT,
# product_name VARCHAR(255) NOT NULL,
# quantity INTEGER NOT NULL,
# price decimal(10,2) NOT NULL);'''
# cursor_obj.execute(statement)


#? USERS TABLE
# statement = '''create table users(
# id INTEGER PRIMARY KEY AUTOINCREMENT,
# username VARCHAR(255) NOT NULL,
# password VARCHAR(255) NOT NULL,
# phone INTEGER NOT NULL,
# email varchar(255) NOT NULL,
# is_super INTEGER NOT NULL
# )'''
# cursor_obj.execute(statement)

#? ITEMS TABLE
# statement = ''' create table items(id INTEGER PRIMARY KEY AUTOINCREMENT,
# quantity INTEGER NOT NULL,
# product_id INTEGER NOT NULL,
# user_id INTEGER NOT NULL,
# foreign key(product_id) references products(id),
# foreign key(user_id) references users(id));'''
# cursor_obj.execute(statement)

#? Inserting admin detail
# cursor_obj.execute('''insert into users(username, password, phone, email,is_super  ) values('admin', 'admin@123', 9876544332, 'admin@gmail.com', 1);''')
# connection_obj.commit()






#### CHECK ADMIN DETAIL
def check_admin_name(admin_name):
    data = cursor_obj.execute('select username from users where is_super = 1')
    return list(data)[0][0] == admin_name

def check_admin_password(password):
    data = cursor_obj.execute('select password from users where is_super = 1')
    return list(data)[0][0] == password



# From PRODUCTS table

def read_all_products():
    data = cursor_obj.execute('select * from products')
    return data

def check_product_name (product_name):   # returns false if product name is present
    for product in read_all_products():
        if product[1] == product_name:
            return False
    return True

def check_quantity(product_name, quantity):
    data = cursor_obj.execute(f'select quantity from products where product_name="{product_name}"')
    if list(data)[0][0] >= quantity:
        return True
    return False

def add_product_quantity(product_name, quantity):
    data = cursor_obj.execute(f'select quantity from products where product_name="{product_name}"')
    cursor_obj.execute(f'update products set quantity={list(data)[0][0]}+{quantity} where product_name = "{product_name}" ')
    connection_obj.commit()

def reduce_product_quantity(product_name,quantity):
    data = cursor_obj.execute(f'select quantity from products where product_name="{product_name}"')
    cursor_obj.execute(f'update products set quantity={list(data)[0][0]}-{quantity} where product_name = "{product_name}"')
    connection_obj.commit()

def insert_product(product_name,quantity,price):
    cursor_obj.execute(f'insert into products(product_name,quantity,price) values("{product_name}",{quantity},{price})')
    connection_obj.commit()

def delete_product(product_name):
    cursor_obj.execute(f'delete from products where product_name="{product_name}"')
    connection_obj.commit()

def update_price(product_name,price):
    cursor_obj.execute(f'update products set price = {price} where product_name="{product_name}"')
    connection_obj.commit()

def get_prod_id(product_name):
    id = cursor_obj.execute(f'select id from products where product_name = "{product_name}"')
    return list(id)[0][0]

def get_prod_name(prod_id):
    name = cursor_obj.execute(f'select product_name from products where id = {prod_id}')
    return list(name)[0][0]

def get_prod_price(prod_id):
    price = cursor_obj.execute(f'select price from products where id = {prod_id}')
    return list(price)[0][0]



#### USER REGISTER
def create_user(username,password,phone,email):
    cursor_obj.execute(f'insert into users(username,password,phone,email,is_super) values("{username}","{password}",{phone}, "{email}",0);')
    data = cursor_obj.execute(f'select id from users where username = "{username}";')
    # cursor_obj.execute(f'''insert into cart(total,user_id) values(0,{list(data)[0][0]})''')
    connection_obj.commit()

def get_user_id(username):
    data = cursor_obj.execute(f'select id from users where username = "{username}";')
    return list(data)[0][0]


#### CHECK USER DETAIL
def check_username(username):
    data = cursor_obj.execute(f'select username from users where is_super = 0')

    for user in list(data):
        if user[0] == username:
            return True
    return False

def check_user_password(user_name,password):
    data = cursor_obj.execute(f'select password from users where username = "{user_name}"; ')
    return list(data)[0][0] == password


### USER'S CART
def display_user_cart(user_id):
    detail = cursor_obj.execute(f'select username,phone,email from users where id = {user_id}')
    variable = list(detail)
    print("Username:", variable[0][0])
    print("Phone no.:", variable[0][1])
    print("Email:", variable[0][2])
    print()
    # Cart diaplay
    data_list = list(cursor_obj.execute(f'select * from items where user_id = {user_id};'))

    if data_list == []:
        print("Your Cart is empty")
        print()
    else:
        print("----------------------------------------")
        print('PRODUCT', 'QUANTITY', 'SUB TOTAL', sep='\t\t')
        print("----------------------------------------")
        for i in data_list:
            print(get_prod_name(i[2]), i[1], get_prod_price(i[2])*i[1], sep='\t\t\t')
        print()
# display_user_cart(2)



# CHECK PRODUCT ID in Items table
def check_prod_id(prod_id, user_id):
    data = cursor_obj.execute(f'select product_id from items where user_id = {user_id}')
    for val in list(data):
        if prod_id == val[0]:
            return True
    return False


def add_prod_user(user_id):
    product = input("Enter product name:")
    if not check_product_name(product):
        # print("Product available")
        product_id = get_prod_id(product)   # Calling prod_id function
        qty = int(input("Enter the quantity you need to add:"))
        if check_quantity(product, qty):

            if check_prod_id(product_id, user_id):
                get_qty = list(cursor_obj.execute(f'select quantity from items where product_id = {product_id} and user_id = {user_id}'))
                cursor_obj.execute(f'update items set quantity = {get_qty[0][0]+qty} where user_id = {user_id} and product_id = {product_id}')
                print("Product added in your cart successfully!")
                reduce_quan_shop = reduce_product_quantity(product, qty)
                connection_obj.commit()
            else:
                add_prod = cursor_obj.execute(f'insert into items(quantity, product_id, user_id) values({qty}, {product_id}, {user_id})')
                print("Product added in your cart successfully!")
                reduce_quan_shop = reduce_product_quantity(product,qty)
                connection_obj.commit()

        else:
            print("Quantity not available in the shop")
    else:
        print("Product not available in the shop")


# add_prod_user(2)  checking the function

def remove_prod_user(user_id):
    user_cart = cursor_obj.execute(f'select * from items where user_id = {user_id}')
    if list(user_cart) == []:
        print("Your cart is empty, can't remove products")
    else:
        prod_name = input('Enter the product you want to remove:')
        if not check_product_name(prod_name):
            prod_id = get_prod_id(prod_name)
            if check_prod_id(prod_id, user_id):
                prod_qty = int(input("Enter the quantity you need to remove:"))

                # Items table - getting product quantity for particular user
                items_qty = list(cursor_obj.execute(f'select quantity from items where product_id = {prod_id} and user_id = {user_id}'))
                if prod_qty < items_qty[0][0]:
                    cursor_obj.execute(f'update items set quantity = {items_qty[0][0]} - {prod_qty} where product_id = {prod_id} and user_id = {user_id}')
                    print("Product quantity reduced successfully!")
                    add_product_quantity(prod_name, prod_qty)

                elif prod_qty == items_qty[0][0]:
                    cursor_obj.execute(f'delete from items where product_id = {prod_id} and user_id = {user_id}')
                    print("Product removed successfully!")
                    add_product_quantity(prod_name, items_qty[0][0])
                else:
                    print(f"can't remove! only {items_qty[0][0]} left in your cart! ")
            else:
                print("This product is not available in your cart!")
        else:
            print("No such Product!")
# remove_prod_user(2)


