from employee import Employee
from manager import Manager

#functie test daca verifica conditia de mostenire, Manager subclasa a Employee
def test_mostenire():
    assert issubclass(Manager, Employee)

#functie verifica daca obiectul m (Manager) este instanta a Employee 
def test_manager_este_employee():
    m=Manager("Bogdan",10000,{"task1":"done"},"CEO")
    assert isinstance(m, Employee)

def test_atribute_manager():
    m=Manager("Bogdan",10000,{"task1":"done"},"CEO")
    assert hasattr(m, "position") #are atributul position
    #intoarce valoarea atributului department
    assert getattr(m, "department")=="433D_Dumitriu_Bogdan-Costin" #atributul department are valoarea corecta

#un Obiect de tip Manager ar trb sa creasca contorul emp_count
def test_emp_count():
    inainte = Employee.emp_count
    m = Manager("Ion", 7000, {"t1": "New"}, "QA")
    assert Employee.emp_count == inainte + 1

#cauta atributul in ob m dupa clasa Manager, dupa Employee unde il gaseste
def test_emp_count_prin_instanta():
    m = Manager("Ion", 7000, {"t1": "New"}, "QA")
    assert m.emp_count == Employee.emp_count

def test_modify_task_mostenit():
    m = Manager("Ion", 7000, {"t1": "New"}, "QA")
    m.modify_task("t1", "In Progress")
    #Metoda este din Employee pt ca Manager nu o are
    assert m.tasks["t1"] == "In Progress"
    #cauta o cheie care nu exista
    assert m.tasks.get("t9")==None


