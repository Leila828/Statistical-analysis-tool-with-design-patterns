import csv
from stats_library.strategies import Analyseur, Moyenne, Mediane, EcartType, Correlation, RegressionLineaire
from stats_library.core import JournalCalculs

def charger_donnees(filepath):
    """Charge les données depuis un fichier CSV."""
    donnees = []
    try:
        with open(filepath, mode='r', encoding='utf-8') as file:
            reader = csv.reader(file)
            # Essayer de sauter l'en-tête s'il existe
            try:
                header = next(reader)
            except StopIteration:
                pass
            
            for row in reader:
                if len(row) >= 2:
                    donnees.append((float(row[0]), float(row[1])))
                elif len(row) == 1:
                    donnees.append(float(row[0]))
    except FileNotFoundError:
        print(f"[ERREUR] Le fichier '{filepath}' n'existe pas.")
        return None
    except ValueError as e:
        print(f"[ERREUR] Format de donnees invalide dans le fichier : {e}")
        return None
    except Exception as e:
        print(f"[ERREUR] Erreur lors du chargement du fichier : {e}")
        return None
    return donnees

def afficher_menu():
    """Affiche le menu principal."""
    print("\n" + "="*60)
    print("BIBLIOTHEQUE D'ANALYSE STATISTIQUE")
    print("="*60)
    print("1. Charger des donnees depuis un fichier CSV")
    print("2. Choisir une methode statistique et calculer")
    print("3. Afficher les donnees chargees")
    print("4. Consulter le journal des calculs")
    print("5. Quitter")
    print("="*60)

def afficher_methodes():
    """Affiche les méthodes statistiques disponibles."""
    print("\nMethodes statistiques disponibles :")
    print("1. Moyenne")
    print("2. Mediane")
    print("3. Ecart-type")
    print("4. Correlation (necessite des paires de valeurs)")
    print("5. Regression Lineaire (necessite des paires de valeurs)")

def choisir_methode():
    """Permet à l'utilisateur de choisir une méthode statistique."""
    afficher_methodes()
    choix = input("\nChoisissez une méthode (1-5) : ").strip()
    
    methodes = {
        "1": Moyenne(),
        "2": Mediane(),
        "3": EcartType(),
        "4": Correlation(),
        "5": RegressionLineaire()
    }
    
    if choix in methodes:
        return methodes[choix], choix
    else:
        print("[ERREUR] Choix invalide.")
        return None, None

def main():
    # Initialisation
    analyseur = Analyseur()
    journal = JournalCalculs()
    donnees_chargees = None
    donnees_simples = None
    donnees_paires = None
    fichier_actuel = None
    
    print("Bienvenue dans la Bibliotheque d'Analyse Statistique !")
    
    while True:
        afficher_menu()
        choix = input("\nVotre choix : ").strip()
        
        if choix == "1":
            # Charger des données depuis CSV
            fichier = input("Entrez le nom du fichier CSV (ou appuyez sur Entrée pour 'data.csv') : ").strip()
            if not fichier:
                fichier = "data.csv"
            
            donnees = charger_donnees(fichier)
            if donnees:
                donnees_chargees = donnees
                fichier_actuel = fichier
                
                # Détecter le type de données (simples ou paires)
                if donnees and isinstance(donnees[0], tuple):
                    donnees_paires = donnees
                    donnees_simples = [d[0] for d in donnees]
                    print(f"[OK] {len(donnees)} paires de donnees chargees depuis '{fichier}'")
                    print(f"   Donnees X : {[d[0] for d in donnees[:5]]}{'...' if len(donnees) > 5 else ''}")
                    print(f"   Donnees Y : {[d[1] for d in donnees[:5]]}{'...' if len(donnees) > 5 else ''}")
                else:
                    donnees_simples = donnees
                    donnees_paires = None
                    print(f"[OK] {len(donnees)} valeurs chargees depuis '{fichier}'")
                    print(f"   Donnees : {donnees[:10]}{'...' if len(donnees) > 10 else ''}")
        
        elif choix == "2":
            # Choisir une méthode et calculer
            if donnees_chargees is None:
                print("[ERREUR] Veuillez d'abord charger des donnees (option 1).")
                continue
            
            methode, num_methode = choisir_methode()
            if methode is None:
                continue
            
            # Vérifier si la méthode nécessite des paires de données
            if num_methode in ["4", "5"]:
                if donnees_paires is None:
                    print("[ERREUR] Cette methode necessite des paires de valeurs (X, Y).")
                    print("   Veuillez charger un fichier CSV avec au moins 2 colonnes.")
                    continue
                donnees_a_utiliser = donnees_paires
            else:
                if donnees_simples is None:
                    print("[ERREUR] Donnees simples non disponibles.")
                    continue
                donnees_a_utiliser = donnees_simples
            
            # Exécuter l'analyse
            try:
                analyseur.set_methode(methode)
                resultat = analyseur.executer_analyse(donnees_a_utiliser)
                
                noms_methodes = {
                    "1": "Moyenne",
                    "2": "Mediane",
                    "3": "Ecart-type",
                    "4": "Correlation",
                    "5": "Regression Lineaire"
                }
                nom_methode = noms_methodes[num_methode]
                
                print(f"\n[RESULTAT] ({nom_methode}) : {resultat}")
                
                if num_methode == "5":
                    pente, intercept = resultat
                    print(f"   Equation : y = {pente:.4f}x + {intercept:.4f}")
                
            except Exception as e:
                print(f"[ERREUR] Erreur lors du calcul : {e}")
        
        elif choix == "3":
            # Afficher les données chargées
            if donnees_chargees is None:
                print("[ERREUR] Aucune donnee chargee.")
            else:
                print(f"\nDonnees chargees depuis '{fichier_actuel}' :")
                if donnees_paires:
                    print(f"   Type : Paires de valeurs (X, Y)")
                    print(f"   Nombre de paires : {len(donnees_paires)}")
                    print(f"   Premieres paires : {donnees_paires[:10]}{'...' if len(donnees_paires) > 10 else ''}")
                else:
                    print(f"   Type : Valeurs simples")
                    print(f"   Nombre de valeurs : {len(donnees_simples)}")
                    print(f"   Donnees : {donnees_simples[:20]}{'...' if len(donnees_simples) > 20 else ''}")
        
        elif choix == "4":
            # Consulter le journal
            logs = journal.consulter()
            if not logs:
                print("\nLe journal est vide. Aucun calcul n'a encore ete effectue.")
            else:
                print(f"\nJournal des Calculs (Singleton) - {len(logs)} entree(s) :")
                print("-" * 60)
                for i, log in enumerate(logs, 1):
                    print(f"{i}. [{log['date']}] {log['methode']}")
                    print(f"   -> Resultat: {log['resultat']}")
                print("-" * 60)
        
        elif choix == "5":
            # Quitter
            print("\nAu revoir !")
            break
        
        else:
            print("[ERREUR] Choix invalide. Veuillez choisir entre 1 et 5.")

if __name__ == "__main__":
    main()
