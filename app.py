import logging as lg
lg.basicConfig(filename = "app.log",
               level = lg.DEBUG,
               format = "[%(asctime)s - %(levelname)s] - %(message)s")
#operations
operations = (
    "1. Balence enquiry",
    "2. Withdrawal\n",
    "3. Deposite\n",
    "4. Transfer\n",
    "5. History\n",
    "6. Exit"
)

#account table
account_details = {12345: 6565,
                   23456:6363
                   }

#users table
user_table = {12345:["Roma","Date of birth",10000],
              23456:["Reddy","6-5-2003",2000]}

#checking user login
def check_login(account_no:int, pin:int):
    #check user are present in account table
    if account_no in account_details:
        #pin validation
        if account_details[account_no]== pin:
            lg.info("user succesfully logined")
            return True
        else:
            lg.warning("Incorrect login credentials")
    else:
        lg.warning("User not found")
        return False   
#Balance enquiry      
def balence_enquiry(account_no):
    lg.debug("User in balence page ")
    if account_no in user_table:
        amount=user_table[account_no][2]
        lg.info(f"{account_no} user current amount {amount}")
        print(f"{account_no} user current amount {amount}")
    else:
        lg.warning("User not found")
        print("User not found")    


#Withdrawal function    
def withdrawal(account_no):
    lg.debug("User in withdrawal page ")
    amount=user_table[account_no][2]
    withdrawal_amount=int(input("Enter withdrawal amount: "))
    if amount >= withdrawal_amount:
        user_table[account_no][2] -=withdrawal_amount
        lg.info(f"{withdrawal_amount} withdrawal successfully and current amount is {user_table[account_no][2]}")
        print(f"{withdrawal_amount} withdrawal successfully and current amount is {user_table[account_no][2]}")
    else:
        lg.warning("Insufficient Amount")
        print("Insufficient Amount")    

#Deposite function
def deposite(account_no):
    lg.debug("User in deposite page ")
    deposite_amount=int(input("Enter deposite amount: "))
    
    user_table[account_no][2] +=deposite_amount
    lg.info(f"{deposite_amount} withdrawal successfully and current amount is {user_table[account_no][2]}")
    print(f"{deposite_amount} withdrawal successfully and current amount is {user_table[account_no][2]}")

#Transfer function
def tranfer(account_no):
    lg.debug("User in transfer page ")
    transfer_account = int(input("Enter transfer account number: "))
    transfer_amount = int(input("Enter the transfer amount: "))
    lg.info(f"Received account is {transfer_account} and amount is {transfer_amount}")
    current_amount = user_table[account_no][2]
    if transfer_account in user_table:
        if transfer_amount <= current_amount: 
            #amount update in accounts
            user_table[account_no][2] -= transfer_amount
            user_table[transfer_account][2] += transfer_amount

            lg.info(f"{transfer_amount} transfer successfully and current balence is {user_table}")
            print(f"{transfer_amount} transfer successfully and current balence is {user_table}")
        else:
            lg.warning("Insufficient amount")
            print("Insufficient amount")
    else:
        lg.warning(f"{transfer_account} user not found")
        print(f"{transfer_account} user not found")    
    


#History function
def history(account_no):
    lg.debug("User in history page ")
    print("Function developing under processing ")

#Exit function
def exit_fun():
    lg.debug("User in exit page ")
    print("Succesfully exited from Online Bank")
    return True



#select operation
def choose_operation(account_no:int, choice:int):
    val = False
    if choice == 1:
        balence_enquiry(account_no=account_no)
    elif choice == 2:
        withdrawal(account_no = account_no)
    elif choice == 3:
        deposite(account_no = account_no)
    elif choice == 4:
        tranfer(account_no = account_no)
    elif choice == 5:
        history(account_no = account_no)
    elif choice == 6:
          val = exit_fun()
    else:
        print("Invalid choise,please select between 1-6")    
    if val:
        return val

#main function
if __name__=="__main__":
    print("Welcome to the Online Banking")
    lg.info("Welcome to the Online Banking")
    account_no = int(input("Please enter your account number :"))
    pin = int(input("Please enter your pin :"))
    lg.info(f"user account number is {account_no} and pin is {pin}")
    while True:
        if check_login(account_no=account_no, pin=pin):
            print(*operations)
            lg.info(operations)
            choice = int(input("select operation(1-6):"))
            exit_fun_val = choose_operation(account_no=account_no, choice= choice)
            if exit_fun_val:
                break
            else:
                lg.warning(f"login credentials incorrect {account_no} and {pin}")
                print(f"login credentials incorrect {account_no} and {pin}")    
                break
