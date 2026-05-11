
# %%
print('gjelkloe werelet')
verzendkosten = 5
productcode = 'A136i'

print(verzendkosten)

print(productcode)

prijs = 9.95
print(prijs)


# %%
rekenvraag = input("Wat is 1+1?")
if rekenvraag == "2":
    print("correct!")
# %%
voornaam = input("wat is jou voornaam?")
achternaam = input("wat is jou achternaam")

print("mijn naam is: " + voornaam + " " + achternaam)
print("mijn naam heeft: " + str(len(voornaam + achternaam)) + " " + "letters.")
print(voornaam.lower())
print(achternaam.upper())


# %%
getal1 = int(input("voer een getal in: "))
getal2 = int(input("voer nog een getal in: "))
optie = input("wat wil je doen? +, -, *, / ")

if optie == "+":
    print(getal1 + getal2)
elif optie == "-":
    print(getal1 - getal2)  
elif optie == "*":
    print(getal1 * getal2)
elif optie == "/":
    print(getal1 / getal2)
# %%
from datetime import date
geboortedag = input("op welke dag ben je geboren?")
geboortemaand = input("in welke maand ben je geboren?")
geboortejaar = input("in welk jaar ben je geboren?")
vandaag = date.today()

leeftijd = vandaag.year - int(geboortejaar)
if vandaag.month < int(geboortemaand) or (vandaag.month == int(geboortemaand) and vandaag.day < int(geboortedag)):
    leeftijd -= 1

maanden_na_verjaardag = (vandaag.month - int(geboortemaand)) % 12
dagen_na_verjaardag = vandaag.day - int(geboortedag)

if dagen_na_verjaardag < 0:
    maanden_na_verjaardag = (maanden_na_verjaardag - 1) % 12
    vorige_maand = (vandaag.month - 1) if vandaag.month > 1 else 12
    if vorige_maand in [1, 3, 5, 7, 8, 10, 12]:
        dagen_in_vorige_maand = 31
    elif vorige_maand == 2:
        if (vandaag.year % 4 == 0 and vandaag.year % 100 != 0) or (vandaag.year % 400 == 0):
            dagen_in_vorige_maand = 29
        else:
            dagen_in_vorige_maand = 28
    else:
        dagen_in_vorige_maand = 30
    dagen_na_verjaardag += dagen_in_vorige_maand

print("jij bent " + str(leeftijd) + " jaar oud, " + str(maanden_na_verjaardag) + " maand(en) en " + str(dagen_na_verjaardag) + " dagen oud.")

# %%
getal = 0
repeat = 56787
while getal < repeat:
    getal += 1
    print("dit is keer nummer: " + str(getal))

# %%
from PyQt6.QtWidgets import QApplication, QWidget

# Only needed for access to command line arguments
import sys

# You need one (and only one) QApplication instance per application.
# Pass in sys.argv to allow command line arguments for your app.
# If you know you won't use command line arguments QApplication([]) works too.
app = QApplication(sys.argv)

# Create a Qt widget, which will be our window.
window = QWidget()
window.show()  # IMPORTANT!!!!! Windows are hidden by default.

# Start the event loop.
app.exec()


# Your application won't reach here until you exit and the event
# loop has stopped
# %%
import sys

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton


# Subclass QMainWindow to customize your application's main window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My App")
        self.setFixedSize(QSize(1000, 500))

        button = QPushButton("Press Me!")
        button.setCheckable(True)
        button.clicked.connect(self.button_1_clicked)

        # Set the central widget of the Window.
        self.setCentralWidget(button)
    
    def button_1_clicked(self):
        print("whahoooooooooooooooooooooooooooooooooooooooooooo")


app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()

print("hallo wereld")
# %%
