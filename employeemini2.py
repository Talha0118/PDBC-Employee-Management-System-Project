

# ------- Mini Project 2: Employee Management System --------
# ------- 1. Project Description -------

# ----------- 2. Database Creation -------------
# ----------- 3. Insert Records -------------
# ---------- 4. Python Functions (Tasks) ------------

from mysql import connector

def get_connection():
    conn = connector.connect(
        user = 'root',
        password = 'root',
        host = 'localhost',
        port = 3306,
        database = 'employee_db'
    )
    return conn

# get_connection()

# A. ----------- A. Employee Record Management ---------
# 1. ----------- add employee ---------

def add_employee():
    emp_id = int(input("Enter Employee ID: "))
    emp_name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    designation = input("Enter Designation: ")
    salary = float(input("Enter Salary: "))
    city = input("Enter City: ")
    joining_date = input("Enter Joining Date (YYYY-MM-DD): ")
    
    conn = get_connection()
    cursor = conn.cursor()
    query = ("insert into employees values (%s,%s,%s,%s,%s,%s,%s)")
    vaule = (emp_id,emp_name,department,designation,salary,city,joining_date)
    cursor.execute(query,vaule)
    conn.commit()
    print('Add Records Successfully...')
    
# add_employee()

# 2. ----------- update employee ---------

def update_employee():
    id = int(input('Enter Employee ID : '))

    print('1. Update Name')
    print('2. Update Department')
    print('3. Update Designation')
    print('4. Update Salary')
    print('5. Update City')
    print('6. Update Joining Date')
    
    choice = int(input("Enter Choice Number: "))
    conn = get_connection()
    cursor = conn.cursor()
    
    if choice == 1:
        name = input("Enter Employee Name: ")
        cursor.execute("update employees set emp_name = %s where emp_id = %s",(name,id))
        conn.commit()
        print('Update Name Successfully..... ')
        
    elif choice == 2:
        dept = input("Enter Department Name: ")
        cursor.execute("update employees set department = %s where emp_id = %s",(dept,id))
        conn.commit()
        print('Update Department Name Successfully..... ')
        
    elif choice == 3:
        desi = input("Enter Designation Name: ")
        cursor.execute("update employees set designation = %s where emp_id = %s",(desi,id))
        conn.commit()
        print('Update Designation Name Successfully..... ')
        
    elif choice == 4:
        salary = input("Enter Salary: ")
        cursor.execute("update employees set salary = %s where emp_id = %s",(salary,id))
        conn.commit()
        print('Update Salary Successfully..... ')
        
    elif choice == 5:
        city = input("Enter City: ")
        cursor.execute("update employees set city = %s where emp_id = %s",(city,id))
        conn.commit()
        print('Update City Successfully..... ')
        
    elif choice == 6:
        date = input("Enter Update Joining Date: ")
        cursor.execute("update employees set joining_date = %s where emp_id = %s",(date,id))
        conn.commit()
        print('Update City Successfully..... ')
    else:
        print("Enter Invalid Number Choice....")
        
# update_employee()

# 3. ----------- delete employee ---------

def delete_employee():
    id = int(input('Enter Employee ID : '))
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("delete from employees where emp_id = %s",(id,))
    conn.commit()
    print("Delete Record Successfully...")
    
# delete_employee()
 
# 4. ----------- delete employee ---------
   
def view_all_employees():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select * from employees")
    records = cursor.fetchall()
    for record in records:
        print(record)
        
# view_all_employees()

# 5. ----------- search employee ---------

def search_employee():
    id = int(input("Enter Employee ID: "))
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select * from employees where emp_id = %s",(id,))
    records = cursor.fetchone()
    print(records)
    
# search_employee()

# 6. ----------- view employees by department ---------

def view_employees_by_department():
    dept = input("Enter Department Name: ")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("select * from employees where department = %s", (dept,))
    records = cursor.fetchall()
    for record in records:
        print(record)
        
# view_employees_by_department()

# B. ----------- B. Salary Management ---------
# 7. ----------- calculate total salary ---------

def calculate_total_salary():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select sum(salary)  from employees")
    record = cursor.fetchone()
    print(f"Total Salary : {record['sum(salary)']}")
    
# calculate_total_salary()

# 8. ----------- calculate average salary ---------

def calculate_average_salary():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select avg(salary) from employees")
    record = cursor.fetchone()
    print(f"Average Salary : {record['avg(salary)']}")
    
# calculate_average_salary()

# 9. ----------- calculate highest salary ---------

def calculate_highest_salary():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select max(salary) from employees")
    record = cursor.fetchone()
    print(f"Highest Salary : {record['max(salary)']}")
    
# calculate_highest_salary()

# 10. ----------- calculate lowest salary ---------

def calculate_lowest_salary():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select min(salary) from employees")
    
    record = cursor.fetchone()
    print(f"Lowest Salary : {record['min(salary)']}")

# calculate_lowest_salary()

# 11. ----------- calculate department salary ---------

def calculate_department_salary():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select department, sum(salary) from employees group by department")
    records = cursor.fetchall()
    for record in records:
        print(f"Department Name: {record['department']}")
        print(f"Salary : {record['sum(salary)']}")
        print("-" * 40 )
        
# calculate_department_salary()

# 12. ----------- display salary above average ---------

def display_salary_above_average():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select * from employees where salary > (select avg(salary) from employees)")
    records = cursor.fetchall()
    for record in records:
        print(record)
        
# display_salary_above_average()

# c. ----------- C. Employee Analytics ---------
# 13. ----------- count total employees ---------

def count_total_employees():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select count(*) from employees")
    record = cursor.fetchone()
    print(f"Total Count OF Employees : {record['count(*)']}")
    
# count_total_employees()
    
# 14. ----------- count department employees ---------

def count_department_employees():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select department , count(*) from employees group by department")
    records = cursor.fetchall()
    for record in records:
        print(f"Department: {record['department']}")
        print(f"Total Salary: {record['count(*)']}")
        print("-" * 40)
    
# count_department_employees()
    
# 15. ----------- display top paid employee ---------    
    
def display_top_paid_employee():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("(select max(salary) from employees)")
    records = cursor.fetchall()
    for record in records:
        print(f"Highest Salary: {record['max(salary)']}")
        
# display_top_paid_employee()

# 15. ----------- display top paid employee ---------    
    
def display_top_paid_employee():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("select * from employees where salary = (select max(salary) from employees)")
    records = cursor.fetchall()
    for record in records:
        print(record)
        
# display_top_paid_employee()

# 16. ----------- display department salary summary ---------

def display_department_salary_summary():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)  
    cursor.execute("select count(*), sum(salary), avg(salary), max(salary) from employees")
    record = cursor.fetchone()
    print(f"Total Employees : {record['count(*)']}")
    print(f"Total Employees Salary : {record['sum(salary)']}")
    print(f"Average salary : {record['avg(salary)']}")
    print(f"Maximum salary : {record['max(salary)']}")
    
# display_department_salary_summary()
    
# 17. ----------- display city wise employees ---------

def display_city_wise_employees():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select city , count(*) from employees group by city")
    records = cursor.fetchall()
    for record in records:
        print(f"City : {record['city']}")
        print(f"City Wise Count : {record['count(*)']}")
        print("-" * 40)
    
# display_city_wise_employees()

# 17. ----------- display experience report ---------

def  display_experience_report():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("select * from employees order by joining_date asc")
    records = cursor.fetchall()
    for record in records:
        print(record)
    
# display_experience_report()

# 5. ----------- 5. Menu-Driven System ---------

def main_menu ():
    while True:
        print("\n========== EMPLOYEE MANAGEMENT SYSTEM ==========")
        print("\n1. Add Employee")
        print("2. Update Employee")
        print("3. Delete Employee")
        print("4. View All Employees")
        print("5. Search Employee")
        print("6. View Employees by Department")
        print("7. Calculate Total Salary")
        print("8. Calculate Average Salary")
        print("9. Calculate Highest Salary")
        print("10. Calculate Lowest Salary")
        print("11. Department-wise Salary")
        print("12. Display Salary Above Average")
        print("13. Count Total Employees")
        print("14. Department-wise Employee Count")
        print("15. Display Top Paid Employee")
        print("16. Department Salary Summary")
        print("17. City-wise Employee Count")
        print("18. Experience Report")
        print("\n0. Exit")

        choice = int(input("\nEnter Your Choice: "))
        
        if choice == 1:
            add_employee()
        elif choice == 2:
            update_employee()
        elif choice == 3:
            delete_employee()
        elif choice == 4:
            view_all_employees()
        elif choice == 5:
            search_employee()
        elif choice == 6:
            view_employees_by_department()
        elif choice == 7:
            calculate_total_salary()
        elif choice == 8:
            calculate_average_salary()
        elif choice == 9:
            calculate_highest_salary()
        elif choice == 10:
            calculate_lowest_salary()
        elif choice == 11:
            calculate_department_salary()
        elif choice == 12:
            display_salary_above_average()
        elif choice == 13:
            count_total_employees()
        elif choice == 14:
            count_department_employees()
        elif choice == 15:
            display_top_paid_employee()
        elif choice == 16:
            display_department_salary_summary()
        elif choice == 17:
            display_city_wise_employees()
        elif choice == 18:
            display_experience_report()
        elif choice == 0:
            print("Thank You! Exiting Employee Management System...")
            break
        else:
            print("Invalid Choice! Please Enter a Number Between 0 and 18.")
            break
            
main_menu()