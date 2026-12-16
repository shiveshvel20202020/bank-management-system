import mysql.connector

mydb=mysql.connector.connect(user='root',passwd='2852',host='localhost',database='bank')

mycursor=mydb.cursor(buffered=True)



def Menu():
    print("*" * 140)
  
    print("MAIN MENU".center(140))
    print("1. Insert Record/Records".center(140))
    print("2. Display Records as per Account Number".center(140))
    print("   a. Sorted as per Account Number".center(140))
    print("   b. Sorted as per Customer Name".center(140))
    print("   c. Sorted as per Customer Balance".center(140))
    print("3. Search Record Details as per the account number".center(140))
    print("4. Update Record".center(140))
    print("5. Delete Record".center(140))
    print("6. Transactions Debit/Withdraw from the account".center(140))
    print("   a. Debit/Withdraw from the account".center(140))
    print("   b. Credit into the account".center(140))
    print("7. Exit".center(140))
    print("*" * 140)
  
    

def MenuSort():
    print("   a. Sorted as per Account Number".center(140))
    print("   b. Sorted as per Customer Name".center(140))
    print("   c. Sorted as per Customer Balance".center(140))
    print("   d. Back".center(140))

def MenuTransaction():
    print("   a. Debit/Withdraw from the account".center(140))
    print("   b. Credit into the account".center(140))
    print("   c. Back".center(140))

def     Create():
    try:
        mycursor.execute('create table bank (ACCNO varchar(10), NAME varchar(20), MOBILE varchar(10), EMAIL varchar(20), ADDRESS varchar(20), CITY varchar(40),COUNTRY varchar(30),BALANCE float((9,2)')
        print("Table Created")
        Insert()
    except:
        print("Table Exists")
        Insert()
 
        
def Insert():
    while True:
       
        Acc = input("Enter account no: ")
        Name = input("Enter Name: ")
        Mob = input("Enter Mobile: ")
        email = input("Enter Email: ")
        Add = input("Enter Address: ")
        City = input("Enter City: ")
        Country = input("Enter Country: ")
        Bal = float(input("Enter Balance: "))
        
        Rec = [Acc, Name.upper(), Mob, email.upper(), Add.upper(), City.upper(), Country.upper(), Bal]
        Cmd = "INSERT INTO BANK VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
        
        mycursor.execute(Cmd, Rec)
        mydb.commit()
        
        ch = input("Do you want to enter more records? (Y/N): ")
        if ch == 'N' or ch == 'n':
            break
        
def DispSortAcc():
    try:
        cmd = "SELECT * FROM BANK ORDER BY ACCNO"
        mycursor.execute(cmd)
        
        F = "%15s %15s %15s %15s %15s %15s %15s %15s"
        print(F % ("ACCNO", "NAME", "MOBILE", "EMAIL ADDRESS", "COMPLETE ADDRESS", "CITY", "COUNTRY", "BALANCE"))
        print("=" * 125)
        
        for i in mycursor:
            for j in i:
                print("%14s" % j, end='')
            print()
        print("=" * 125)
    except:
        print("Table doesn't exist")


def DispSortName():
    try:
        cmd = "SELECT * FROM BANK ORDER BY NAME"
        mycursor.execute(cmd)
        
        F = "%15s %15s %15s %15s %15s %15s %15s %15s"
        print(F % ("ACCNO", "NAME", "MOBILE", "EMAIL ADDRESS", "COMPLETE ADDRESS", "CITY", "COUNTRY", "BALANCE"))
        print("=" * 125)
        
        for i in mycursor:
            for j in i:
                print("%14s" % j, end='')
            print()
        print("=" * 125)
    except:
        print("Table doesn't exist")
        
def DispSortBal():
    try:
        cmd = "SELECT * FROM BANK ORDER BY BALANCE"
        mycursor.execute(cmd)
        
        F = "%15s %15s %15s %15s %15s %15s %15s %15s"
        print(F % ("ACCNO", "NAME", "MOBILE", "EMAIL ADDRESS", "COMPLETE ADDRESS", "CITY", "COUNTRY", "BALANCE"))
        print("=" * 125)
        
        for i in mycursor:
            for j in i:
                print("%14s" % j, end='')
            print()
        print("=" * 125)
    except:
        print("Table doesn't exist")
        

def DispSearchAcc():  
    try:
        cmd = "SELECT * FROM BANK"
        mycursor.execute(cmd)
        
        ch = input("Enter the account number to be searched: ")
        found = False
        
        for i in mycursor:
            if i[0] == ch:
                found = True
                print("=" * 125)
                F = "%15s %15s %15s %15s %15s %15s %15s %15s"
                print(F % ("ACCNO", "NAME", "MOBILE", "EMAIL ADDRESS", "COMPLETE ADDRESS", "CITY", "COUNTRY", "BALANCE"))
                print("=" * 125)
                for j in i:
                    print('%14s' % j, end='')
                print()
                break
        
        if not found:
            print("Record not found")
    except:
        print("Table doesn't exist")
        
        

def Update(): 
    try:
        cmd = "SELECT * FROM BANK"
        mycursor.execute(cmd)
        
        A = input("Enter the account number whose details are to be changed: ")
        
        for i in mycursor:
            i = list(i)
            if i[0] == A:
                ch = input("Change Name (Y/N): ")
                if ch.lower() == 'y':
                    i[1] = input("Enter Name: ").upper()
                
                ch = input("Change Mobile (Y/N): ")
                if ch.lower() == 'y':
                    i[2] = input("Enter Mobile: ")
                
                ch = input("Change Email (Y/N): ")
                if ch.lower() == 'y':
                    i[3] = input("Enter Email: ").upper()
                
                ch = input("Change Address (Y/N): ")
                if ch.lower() == 'y':
                    i[4] = input("Enter Address: ").upper()
                
                ch = input("Change City (Y/N): ")
                if ch.lower() == 'y':
                    i[5] = input("Enter City: ").upper()
                
                ch = input("Change Country (Y/N): ")
                if ch.lower() == 'y':
                    i[6] = input("Enter Country: ").upper()
                
                ch = input("Change Balance (Y/N): ")
                if ch.lower() == 'y':
                    i[7] = float(input("Enter Balance: "))
                
                cmd = "UPDATE BANK SET NAME=%s, MOBILE=%s, EMAIL=%s, ADDRESS=%s, CITY=%s, COUNTRY=%s, BALANCE=%s WHERE ACCNO=%s"
                val = (i[1], i[2], i[3], i[4], i[5], i[6], i[7], i[0])
                mycursor.execute(cmd, val)
                mydb.commit()
                
                print("Account Updated")
                break
        
        else:
            print("Record not found")
    except:
        print("No such table")
        
def Delete():  
    try:
        cmd = "SELECT * FROM BANK"
        mycursor.execute(cmd)
        
        A = input("Enter the account number whose details are to be deleted: ")
        
        for i in mycursor:
            i = list(i)
            if i[0] == A:
                cmd = "DELETE FROM BANK WHERE ACCNO=%s"
                val = (i[0], )
                mycursor.execute(cmd, val)
                mydb.commit()
                print("Account Deleted")
                break
        else:
            print("Record not found")
    
    except:
        print("No such table")
 
        
 
def Debit():  # Function to withdraw the amount while ensuring a minimum balance of Rs 5000
    try:
        cmd = "SELECT * FROM BANK"
        mycursor.execute(cmd)
        
        print("Please note that the money can only be debited if a minimum balance of Rs 5000 exists.")
        acc = input("Enter the account number from which the money is to be debited: ")
        
        for i in mycursor:
            i = list(i)
            if i[0] == acc:
                Amt = float(input("Enter the amount to be withdrawn: "))
                if i[7] - Amt >= 5000:
                    i[7] -= Amt
                    cmd = "UPDATE BANK SET BALANCE=%s WHERE ACCNO=%s"
                    val = (i[7], i[0])
                    mycursor.execute(cmd, val)
                    mydb.commit()
                    print("Amount Debited")
                    break
                else:
                    print("There must be a minimum balance of Rs 5000.")
                    break
        else:
            print("Record not found")
    except:
        print("An error occurred.")
        

def Credit():  
    try:
        cmd = "SELECT * FROM BANK"
        mycursor.execute(cmd)
        
        acc = input("Enter the account number to which the money is to be credited: ")
        
        for i in mycursor:
            i = list(i)
            if i[0] == acc:
                Amt = float(input("Enter the amount to be credited: "))
                i[7] += Amt
                cmd = "UPDATE BANK SET BALANCE=%s WHERE ACCNO=%s"
                val = (i[7], i[0])
                mycursor.execute(cmd, val)
                mydb.commit()
                print("Amount Credited")
                break
        else:
            print("Record not found")
    except:
        print("Table doesn't exist")


while True:
    Menu()
    ch = input("Enter your choice: ")
    
    if ch == "1":
        Create()
    elif ch == "2":
        while True:
            MenuSort()
            ch1 = input("Enter choice a/b/c/d: ")
            if ch1 in ['a', 'A']:
                DispSortAcc()
            elif ch1 in ['b', 'B']:
                DispSortName()
            elif ch1 in ['c', 'C']:
                DispSortBal()
            elif ch1 in ['d', 'D']:
                print("Back to the main menu")
                break
            else:
                print("Invalid choice")
    elif ch == "3":
        DispSearchAcc()
    elif ch == "4":
        Update()
    elif ch == "5":
        Delete()
    elif ch == "6":
        while True:
            MenuTransaction()
            ch1 = input("Enter choice a/b/c: ")
            if ch1 in ['a', 'A']:
                Debit()
            elif ch1 in ['b', 'B']:
                Credit()
            elif ch1 in ['c', 'C']:
                print("Back to the main menu")
                break
            else:
                print("Invalid choice")
    elif ch == "7":
        print("Exiting...")
        break
    else:
        print("Wrong choice entered")
