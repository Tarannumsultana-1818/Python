import re
import csv

#---------Decorator----------
def logger(func):
    def wrapper(*args,**kwargs):
        print(f"\[LOG] Executing:{func.__name__}")
        return func(*args,**kwargs)
    return wrapper

#-----------Class------------
class RecordManager:
    def __init__(self):
        self.data=[]

     #----------Validation regex-------
    def validate_email(self,email):
        pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return re.match(pattern,email)
    
    #------------Add record------------
    @logger
    def add_record(self):
        name=input('Enter Name:')
        age=input('Enter Age:')
        email=input('Enter Email:')
        salary=float(input('Enter Salary:'))

        if not self.validate_email(email):
            print("INVALID EMAIL")
            return
        
        record = {
            "name":name,
            "age":age,
            "email":email,
            "salary":salary
        }
        
        self.data.append(record)
        print("Record added Successfully")

    #--------view Records------------------
    @logger
    def view_record(self):
        if len(self.data)==0:
            print("NO RECORD FOUND.....")
            return
        
        for i in range (len(self.data)):
            print(self.data[i])

    #---------Search-----------------
    @logger
    def search_record(self):
        name=input('Enter name to search :')
        found=False

        for record in self.data:
            if record["name"].lower()==name.lower():
                print('found:',record)
                found=True

        if not found:
            print('Record not Found')

    #-------UPDATE-------------
    @logger
    def update_record(self):
        name=input("Enter name to Update:")

        for record in self.data:
            if record["name"].lower()==name.lower():
                record["age"]=int(input("Enter new Age:"))
                record["salary"]=float(input("Enter new Salary:"))
                print("Record updated.")
                return
        
        print("Record not found.")

    #---------DELETE---------
    @logger
    def delete_record(self):
        name=input("Enter name to Delete:")

        for record in self.data:
            if record["name"].lower()==name.lower():
                self.data.remove(record)
                print("Rcord Deleted.")
                return

        print("Recor not found.")   

    #------Save CSV-----------
    @logger
    def save_to_csv(self):
        if len(self.data)==0:
            print("No data to save.....") 
            return

        with open("data.csv","w",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=self.data[0].keys())
            writer.writeheader()
            writer.writerows(self.data)

        print("Data saved to CSV")

    #----------Load CSV-----------
    @logger
    def load_from_csv(self):
        try:
            with open("data.csv","r") as f:
                reader=csv.DictReader(f)
                self.data=[row for row in reader]

            print("Data loaded from CSV")

        except FileNotFoundError:
            print("No CSV file found!")

    #----------Sort(Lambda)----------
    @logger
    def sort_by_salary(self):
        if len(self.data)==0:
            print("No data to sort")
            return
  
        sorted_data = sorted(self.data, key=lambda x: float(x["salary"]))
        for record in sorted_data:
         print(record)

    #-----------Filter(Generator)--------
    def high_salary_generator(self):
        for record in self.data:
            if float(record["salary"])>50000:
                yield record


    @logger
    def show_high_salary(self):
        result=self.high_salary_generator()
        for r in result:
            print(r)

        
#--------------MENU---------------
def menu():
    print("\n------Smart Data Management System--------")
    print("1.Add Record")
    print("2.view Record")
    print("3.Search Record")
    print("4.Update Record")
    print("5.Delete Record")
    print("6.Save to CSV")
    print("7.Load from CSV")
    print("8.Sort from Salary")
    print("9.High Salary Filter")
    print("10.Exit")

#------------Main-----------
def main():
    manager=RecordManager()

    while True:
        menu()
        choice=input("Enter your choice :")

        if choice=="1":
            manager.add_record()

        elif choice=="2":
            manager.view_record()
        
        elif choice=="3":
            manager.search_record()

        elif choice=="4":
            manager.update_record()
        
        elif choice=="5":
            manager.delete_record()
        
        elif choice=="6":
            manager.save_to_csv()
        
        elif choice=="7":
            manager.load_from_csv()
        
        elif choice=="8":
            manager.sort_by_salary()
        
        elif choice=="9":
            manager.show_high_salary()
            
        elif choice=="10":
            print("Exiting.........")

        else:
            print("Invalid choice")

if __name__ =="__main__":
    main()