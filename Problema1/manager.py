from employee import Employee, emp1
from math import ceil

X=len("Bogdan-Costin")
Y=len("Dumitriu")

class Manager(Employee):
    mgr_count = 0
    def __init__(self,name,salary,task,position,department="433D_Dumitriu_Bogdan-Costin"):
        super().__init__(name,salary)
        self.tasks = task
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def display_employee(self):
        if X%6==0:
            print(f"Salariu: {self.salary}")
        elif X%6==1:
            print(f"Nume: {self.name}")
        elif X%6==2:
            print(f"Departamentul: {self.department}")
        elif X%6==3:
            print(f"Task (key): {list(self.tasks.keys())}")
        elif X%6==4:
            print(f"Pozitia: {self.position}")
        else:
            print(f"Status (value): {list(self.tasks.values())}")

manageri=[]
nr_manageri=ceil(Y/5)
nr_taskuri=ceil(Y/6)

#if ... pentru pytest
if __name__ == "__main__":
    for i in range(nr_manageri):
        print(f"Manager {i+1}:")
        name=input("Nume: ")
        salary=input("Salariu: ")
        position=input("Pozitia: ")
        task={}
        while len(task)<nr_taskuri:
            task_name=input(f"Task {len(task)+1} (key): ")
            if task_name in task:
                print("Task-ul exista deja. Introduceti un alt task.")
                continue
            task_status=input(f"Status {len(task)+1} (value): ")
            task[task_name]=task_status
        manageri.append(Manager(name,salary,task,position))

    print ("Angajati:")
    emp1.display_employee()

    print ("Manageri:")
    for mgr in manageri:
        mgr.display_employee()

    print(f"emp_count, prin instanta Employee: {emp1.emp_count}")
    print(f"emp_count, prin instanta Manager: {manageri[0].emp_count}")
    print(f"mgr_count: {Manager.mgr_count}")