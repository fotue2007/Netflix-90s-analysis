## **Analyse Exploratoire des Données (EDA) : L'Ére Netflix des Années 90**





### 		 **Introduction**

Ce projet de Data Analysis vise à explorer le jeu de données historique de Netflix pour en extraire des tendances spécifiques à la décennie 1990-1999. À travers ce projet, j'applique les principes fondamentaux de la science des données : nettoyage, transformation, analyse statistique et communication visuelle des résultats.



L'enjeu est de comprendre comment l'offre cinématographique de l'époque est représentée sur la plateforme aujourd'hui.



###  		**Architecture du Code**

Le script est conçu de manière modulaire pour respecter les bonnes pratiques de programmation. Chaque étape du pipeline est isolée dans une fonction spécifique :



* ##### Diagnostic\_donnees(df) :



Objectif : Analyse de la qualité de la donnée avant traitement.



Action : Identifie les valeurs manquantes (NaN) et affiche les types de colonnes (Dtypes). C'est une étape cruciale pour éviter les erreurs de calcul ultérieures.



* ##### Preparer\_donnees(df) :



Objectif : "Data Wrangling" ou nettoyage.



Action : Convertit les types object en string native de Pandas pour optimiser la mémoire et faciliter les manipulations de texte.



* ##### Analyser\_films\_90s(df) :



Objectif : Filtrage et Business Logic.



Action : Utilise des masques booléens pour isoler les films des années 90, calcule le mode (la durée la plus fréquente) et identifie des segments spécifiques comme les films d'action de moins de 90 minutes.



* ##### fonction de visualisation  :



Objectif : Data Storytelling.



Action : Génère des fichiers .png exportables pour présenter les résultats de manière synthétique.



### &nbsp;	Analyses \& Visualisations

Le projet génère quatre types de visualisations critiques pour comprendre le dataset :

##### 

* ###### Distribution des Durées : Un histogramme permettant d'observer la concentration des formats (ex: standard de 90 min vs films longs).

###### 

* ###### Proportion Films vs Séries : Un diagramme circulaire montrant la domination historique du format "Movie".

###### 

* ###### Top 5 Pays Producteurs : Une analyse géographique révélant l'influence des différentes industries cinématographiques durant les années 90.

###### 

* ###### Évolution Temporelle : Un graphique linéaire qui trace la croissance du nombre de sorties annuelles de 1990 à 1999.
