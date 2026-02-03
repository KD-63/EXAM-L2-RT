# phrase = input("entrer une phrase")
# print(phrase.casefold())
# mot= phrase.split()
# print("",mot)

# nombremot = len(mot)
# print("le nombre total de mot est ", nombremot)
# maximum = mot[0]

# for m in mot:
#     if len(m) > len(maximum):
#         maximum=m

# print("le mot le plus long est : ", maximum)       

# voyelle = "aeiouy"
# nombredevoyelle = 0
# for A in phrase:
#     if A in voyelle:
#         nombredevoyelle +=1

# nouv_mot = []

# for m in mot:
#     if len(m) % 2 == 0:
#         nouv_mot.append(m.upper())
#     else:
#         nouv_mot.append(m)

# nouvelle_phrase = " ".join(nouv_mot)    
# print("la nouvelle phrase est :", nouvelle_phrase)       

#    PROBLEME2

students = [
    ("Ali", 12),
    ("Fatou", 17),
    ("Moussa", 9),
    ("Awa", 14),
    ("Ibrahima", 7)
]

def etudiant(liste_eleves):
    total = 0
   
    note_max = liste_eleves[0][1]
    note_min = liste_eleves[0][1]
    
    for eleve in liste_eleves:
        note = eleve[1]
        total = total + note
        
        if note > note_max:
            note_max = note
            
        if note < note_min:
            note_min = note
            
    moyenne = total / len(liste_eleves)
    
    return moyenne, note_max, note_min


print("LISTE DES ÉTUDIANTS :")
for nom, note in students:
   
    print("- " + nom.upper() + " : " + str(note) + "/20")


moy, nmax, nmin = etudiant(students)

admis = []
ajournes = []
for nom, note in students:
    if note >= 10:

        admis.append(nom.capitalize()) 
    else:
        ajournes.append(nom.capitalize())

print("-" * 20)
print("Moyenne de la classe :", moy)
print("Note maximale :", nmax)
print("Note minimale :", nmin)
print("Admis :", admis)
print("Ajournés :", ajournes)


PRIBLE 3

import turtle
import random


def dessiner_carre(taille):
    for i in range(4):
        turtle.forward(taille)
        turtle.left(90)
