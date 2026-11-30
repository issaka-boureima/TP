module = "Programmation Python"
note_cc = 14.0
note_projet = 16.0
note_examen = 12.5

moyenne = note_cc * 0.20 + note_projet * 0.20 + note_examen * 0.60

print(f"Module : {module}")
print(f"Moyenne pondérée : {moyenne:.2f}/20")

if moyenne >= 10:
    print("Module validé")
else:
    print("Module non validé")