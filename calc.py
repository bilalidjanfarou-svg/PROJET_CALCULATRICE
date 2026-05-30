# Votre Projet Calculatrice
# Nom : DJANFAROU
# Description : Calculatrice de moyenne pondérée avec mention
# ================================

# Message de bienvenue
print("=" * 40)
print("  Bienvenue dans ma calculatrice !")
print("=" * 40)

# --- VARIABLES ---
notes = []
continuer = True

# --- SAISIE DES NOTES ---
while continuer:
    matiere = input("\nNom de la matière : ")
    
    # Validation du type
    print("Type : 1=Examen  2=Devoir  3=TP")
    choix_type = input("Votre choix (1/2/3) : ")
    
    if choix_type == "1":
        type_note = "examen"
    elif choix_type == "2":
        type_note = "devoir"
    else:
        type_note = "tp"
    
    # Validation de la note
    note = float(input("Note /20 : "))
    if note < 0 or note > 20:
        print("Note invalide ! Elle doit être entre 0 et 20.")
        continue
    
    coeff = int(input("Coefficient (1, 2, 3...) : "))
    
    # Ajout à la liste
    notes.append({
        "matiere": matiere,
        "type": type_note,
        "note": note,
        "coeff": coeff
    })
    
    print(f"Note ajoutée : {matiere} — {note}/20 (coeff {coeff})")
    
    autre = input("\nAjouter une autre note ? (o/n) : ")
    if autre.lower() != "o":
        continuer = False

# --- CALCUL DE LA MOYENNE PONDÉRÉE ---
poids = {"examen": 0.40, "devoir": 0.30, "tp": 0.30}

total_exam, coeff_exam = 0, 0
total_dev,  coeff_dev  = 0, 0
total_tp,   coeff_tp   = 0, 0

for n in notes:
    if n["type"] == "examen":
        total_exam += n["note"] * n["coeff"]
        coeff_exam += n["coeff"]
    elif n["type"] == "devoir":
        total_dev += n["note"] * n["coeff"]
        coeff_dev += n["coeff"]
    else:
        total_tp += n["note"] * n["coeff"]
        coeff_tp += n["coeff"]

moy_exam = total_exam / coeff_exam if coeff_exam > 0 else None
moy_dev  = total_dev  / coeff_dev  if coeff_dev  > 0 else None
moy_tp   = total_tp   / coeff_tp   if coeff_tp   > 0 else None

total, poids_total = 0, 0
if moy_exam is not None:
    total += moy_exam * poids["examen"]
    poids_total += poids["examen"]
if moy_dev is not None:
    total += moy_dev * poids["devoir"]
    poids_total += poids["devoir"]
if moy_tp is not None:
    total += moy_tp * poids["tp"]
    poids_total += poids["tp"]

moyenne = total / poids_total if poids_total > 0 else 0

# --- MENTION ---
if moyenne >= 16:
    mention = "Très Bien"
elif moyenne >= 14:
    mention = "Bien"
elif moyenne >= 12:
    mention = "Assez Bien"
elif moyenne >= 10:
    mention = "Passable"
else:
    mention = "Insuffisant"

# --- AFFICHAGE DU RÉSULTAT ---
print("\n" + "=" * 40)
print("        RÉSULTATS DU SEMESTRE")
print("=" * 40)
if moy_exam is not None:
    print(f"  Examens  (40%) : {moy_exam:.2f}/20")
if moy_dev is not None:
    print(f"  Devoirs  (30%) : {moy_dev:.2f}/20")
if moy_tp is not None:
    print(f"  TP/Projets(30%): {moy_tp:.2f}/20")
print("-" * 40)
print(f"  Moyenne générale : {moyenne:.2f}/20")
print(f"  Mention          : {mention}")
print("=" * 40)