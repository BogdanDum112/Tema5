import pandas as pd
import matplotlib.pyplot as plt

X=len("Bogdan-Costin")
Y=len("Dumitriu")

#functie genereaza grafic
def genereaza_grafice(locatie_imagini):
    plt.close("all")


    df=pd.read_csv("data.csv")


    plt.figure()
    for coloana in ["Durata", "Puls", "MaxPuls", "Calorii"]:
        plt.plot(df[coloana], label=coloana)
    plt.title("Toate valorile")
    plt.legend()
    plt.savefig(f"{locatie_imagini}/toate.png")

    primeleX=df.head(X)
    plt.figure()
    for coloana in ["Durata", "Puls", "Calorii"]:
        plt.plot(primeleX[coloana], label=coloana)
    plt.title(f"Primele {X} valori")
    plt.legend()
    plt.savefig(f"{locatie_imagini}/primele.png")  


    ultimeleY=df.tail(Y)
    if X%6==0:
        culoare1='black'
        culoare2='red'
        marker='o'
    elif X%6==1:
        culoare1='blue'
        culoare2='yellow'
        marker='^'
    elif X%6==2:
        culoare1='red'
        culoare2='blue'
        marker='*'
    elif X%6==3:
        culoare1='orange'
        culoare2='green'
        marker='+'
    elif X%6==4:
        culoare1='orange'
        culoare2='blue'
        marker='.'
    else:
        culoare1='green'
        culoare2='blue'
        marker='D'


    plt.figure()
    plt.plot(ultimeleY["Durata"], color=culoare1, marker=marker, label="Durata")
    plt.plot(ultimeleY["Puls"], color=culoare2, marker=marker, label="Puls")
    plt.title(f"Ultimele {Y} valori")
    plt.legend()
    plt.savefig(f"{locatie_imagini}/ultimele.png")   


if __name__ =="__main__": 
    genereaza_grafice("static/imagini")
    plt.show()
    
    
