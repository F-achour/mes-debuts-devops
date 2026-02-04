# On définit les données 
salaire = 2500
depenses = 1800
# On fait le calcul
reste_a_vivre = salaire-depenses
# On affiche le résulatat print ("Aprés avoir payé les factures, il me reste :")
print(reste_a_vivre)

# On definit le mot de passe secret 
secret = "devops2026"
# On crée une tentative (vous pouvez changer de texte)
tentative = "devops2026"
# La condition magique
if tentative == secret:
    print("Accés autorisé : Bienvenue dans le système !")
else:
    print("Accés refusé : Mot de passe incorrect.")

print ("--- Début de la vérification des serveurs ---")
# La boucle qui compte de 1 à 5 
for i in range(1, 6):
    print("Vérification du serveur numéro " +str(i) + " : OK")
print("--- Toutes les machines sont opérationnelles ---")
       