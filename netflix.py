
# Importing pandas and matplotlib
import pandas as pd
import matplotlib.pyplot as plt

def diagnostic_donnees(df):
    """ÉTAPE 1 : Vérification de l'intégrité des données."""
    print("--- Diagnostic EDA ---")
    presence_na = df.isna().any().any()
    print(f"Présence de valeurs manquantes : {presence_na}")
    print(df.info())
    print(presence_na)
    if presence_na:
        print(df.isna().sum())
    print("-" * 30)

def preparer_donnees(df):
    """ÉTAPE 2 : Nettoyage et typage des colonnes."""
# Conversion object -> string
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].astype("string")
    
  
    
    return df

def analyser_films_90s(df):
    """ÉTAPE 3 & 4 : Filtrage et calculs statistiques."""
    mask_90s = (df["release_year"] >= 1990) & (df["release_year"] <= 1999)
    films_90s = df[mask_90s & (df["type"] == "Movie")].copy()
    
# Calcul du mode
    
    duration1 = films_90s.groupby("duration")["show_id"].count().sort_values(ascending=False)

    duration = duration1.index[0]
    
# Calcul des films d'action courts
    films_action = films_90s[films_90s["genre"] == "Action"]
    nb_action_courts = len(films_action[films_action["duration"] < 90])
    
    print(f"Analyse des années 90 terminée.")
    print(f"Durée la plus fréquente : {duration} min")
    print(f"Films d'action < 90 min : {nb_action_courts}")
    return films_90s

def visualiser_resultats(df):
    """ÉTAPE 5 : Génération du graphique."""
    plt.figure(figsize=(10, 6))
    plt.hist(df['duration'], bins=20, color='#3498db', edgecolor='white')
    plt.title('Distribution des durées de films (1990-1999)')
    plt.xlabel('Minutes')
    plt.ylabel('Nombre de films')
    plt.savefig('distribution_90s.png')
    plt.show()

def visualiser_types(df):
    type_counts = df['type'].value_counts()
    plt.figure(figsize=(7, 7))
    plt.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%', colors=['#e74c3c', '#34495e'])
    plt.title('Proportion de Films vs Séries')
    plt.savefig('repartition_types.png')
    plt.show()
def visualiser_pays(df_90s):
    # On prend les 5 premiers pays (en gérant les éventuels NA)
    top_pays = df_90s['country'].value_counts().head(5)
    top_pays.plot(kind='bar', color='#9b59b6')
    plt.title('Top 5 des pays producteurs (Années 90)')
    plt.xticks(rotation=45)
    plt.savefig('top_pays.png')
    plt.show()
def visualiser_evolution_90s(df_90s):
    evolution = df_90s.groupby('release_year').size()
    plt.figure(figsize=(10, 5))
    plt.plot(evolution.index, evolution.values, marker='o', linestyle='-', color='#f1c40f')
    plt.title('Nombre de sorties Netflix par année (1990-1999)')
    plt.grid(True, alpha=0.3)
    plt.savefig('evolution_sorties.png')
    plt.show()

# --- BLOC D'EXÉCUTION PRINCIPAL ---
if __name__ == "__main__":
    # Chargement
    data = pd.read_csv("netflix_data.csv")
    
    # Pipeline de traitement
    diagnostic_donnees(data)
    data = preparer_donnees(data)
    films_90s = analyser_films_90s(data)
    visualiser_resultats(films_90s)
    visualiser_types(data)
    visualiser_pays(films_90s)
    visualiser_evolution_90s(films_90s)

