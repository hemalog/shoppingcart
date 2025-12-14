import database
import admin
import user


def main():
    print("------------WELCOME------------")
    print()
    print('----------HOME PAGE----------')
    while True:
        option = int(input('''Enter 1 for user login
Enter 2 for Register
Enter 3 for Admin login
Enter 4 to Exit
Enter the Option:'''))
        print()
        
        if option == 1:
            login()
        elif option == 2:
            print('---------REGISTER PAGE---------')
            register()
        elif option == 3:
            admin_login()
        elif option == 4:
            print('Thank You! visit again')
            break
        else:
            print("Invalid option, Please choose again!")
            print()

def admin_login():
    print('-------ADMIN LOGIN PAGE-------')
    admin_name = input('Enter the admin name:')
    if database.check_admin_name(admin_name):
        password = input('Enter the password:')
        if database.check_admin_password(password):
            print('Login successfully')
            print()
            admin.main_page()

        else:
            print('Incorrect password')
            print()
    else:
        print('Invalid admin name')
        print()



def register():

    username = input('Enter the username:')
    if database.check_username(username):
        print('User already exist!')
        register()  # Recursion
        print()

    else:
        password = input('Enter the Password:')
        phone_no = int(input('Enter the Phone no.:'))
        email = input('Enter the email:')
        database.create_user(username, password, phone_no, email)
        print('Registered successfully! Please login. ')
        print()



def login():
    print('----------LOGIN PAGE----------')
    user_name = input('Enter User name:')
    if database.check_username(user_name):
        password = input('Enter Password:')
        if database.check_user_password(user_name, password):
            print('Login Successfully!')
            user_id = database.get_user_id(user_name)
            print()
            user.main_page(user_id)

        else:
            print('Invalid Password!')
            print()
    else:
        print('Invalid username! Please Register')
        print()


main()