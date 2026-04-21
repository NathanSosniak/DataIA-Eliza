# StudAI - Conception d'un chatbot de productivité

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;StudAI est le bot Discord de **productivité** par excellence pensé pour les lycéens et étudiants français. Conçu autour d'un **algorithme** python et de 2 **LLMs importés en local**, il offre la possibilité de planifier son travail, synthétiser des informations et poser ses questions à un "professor chatbot".  

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;De plus, le recourt aux **fonctions asynchrones** garantit une efficacité maximale lorsque plusieurs élèves en même temps utilisent notre service. Finalement, en accord avec le **RGPD**, notre application respecte les données des utilisateurs servant à créer la mémoire de nos modèles.

---

## Installation

**Prérequis:** Python 3.12.3+

### 1. Cloner le repository:

```bash
git clone git@github.com:EpitechBachelorPromo2028/B-AIA-210-LIL-2-1-eliza-10.git
```

### 2. Installer les Large Language Models en local:

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama run ministral-3:8b
ollama run llama3.1:8b
```

### 3. Setup un bot discord via Discord Portal:

Avant de lancer le code, vous devez enregistrer le bot sur [Discord Developer Portal](https://discord.com/developers/applications).

#### A. Création de l'Application
1. Cliquez sur le bouton **"Nouvelle Application"** en haut à droite.
2. Donnez un nom à votre bot (ex: `StudAI`) et acceptez les conditions.

#### B. Configuration du Bot
1. Allez dans l'onglet **"Installation"** dans le menu de gauche.

    * Dans la partie **"Contextes d'installation"**, sélectionner uniquement la méthode **"Installation pour une guilde"**.
    * Dans la partie **"Paramètres d'installation par défaut"**, ajoutez **"applications.commands"** et **"bot"** au champ d'application et **"Administrateur"** aux permissions.

2. Pour que le bot puisse lire les messages et gérer les membres, vous devez activer les **Intents** suivants tout en bas de la page **"Bot"** :

    * **Presence Intent** : Pour voir le statut des membres.
    * **Server Members Intent** : Pour gérer les membres et l'XP.
    * **Message Content Intent** : **Obligatoire** pour que le bot puisse lire les commandes et interagir avec l'IA.

⚠️ *N'oubliez pas de cliquer sur **"Sauvegarder les changements"** après avoir activé ces options.*

#### C. Invitation du Bot sur votre serveur
1. Rendez vous dans l'onglet **"Installation"** puis copier le lien d'installation.
2. **Collez-le dans votre navigateur** pour inviter le bot sur votre serveur.


### 4. Créer les variables d'environnement à la racine du dossier [Chatbot](./Chatbot/):

```bash
DISCORD_TOKEN=[Token de votre bot Discord]
CHANNEL_ID=[ID de votre channel]
GUILD=[ID de votre serveur]
XP_FILE="data/data_xp.json"
TASK_FILE="data/data_task.json"
```

1. Accéder au **DISCORD_TOKEN**:
    * Dans [Discord Developer Portal](https://discord.com/developers/applications), allez dans l'onglet **"Bot"** du menu de gauche.
    * Cliquez sur **"Réinitialiser le Token"** (ou **"Copier le Token"**) pour obtenir votre jeton d'accès.

    > **IMPORTANT :** Ne partagez jamais ce token. Copiez-le immédiatement dans votre fichier `.env` sous la variable `DISCORD_TOKEN`.

1. **CHANNEL_ID** et **GUILD_ID**:
    * Activer le mode développeur dans les paramètres de Discord
    * **CHANNEL_ID** -> clique droit sur le salon puis copier l'identifiant du salon.
    * **GUILD_ID** -> clique droit sur le serveur puis copier l'identifiant du serveur.

### 5. Créer et activer un environnement virtuel:

```bash
python -m venv .venv
source .venv/bin/activate      # Linux / macOS
.venv\Scripts\activate         # Windows
```

### 6. Installer les dépendances:

```bash
cd B-AIA-210-LIL-2-1-eliza-10/Chatbot
pip install -r requirements.txt
```

### 7. Lancer le bot:

```bash
python3 main.py
```

---

## Fonctionnalités

### 📝 To-Do List

La création d'une to-do list permet à chaque étudiant de planifier sa journée et de gagner du temps en étant organisé.

- **/add_todo \<title\> \<task\> \<deadline\> \<repeat_reminder\>**  
Ajouter une tâche à sa liste :
    - title : titre de la tâche
    - task : description de la tâche
    - deadline (optionnelle) : date de rendu final de la tâche
    - repeat_reminder (optionnel) : True ou False, 24H avant la deadline, un rappel est envoyé à l'utilisateur toutes les 30 minutes

- **/finish_todo \<number\>**  
Marquer une tâche comme finie :
    - number : ID de la tâche à marquer comme terminée

- **/todo**  
Permet de visualiser l'ensemble de ses tâches actuellement enregistrées

- **/clear_todo**  
Supprime la totalité des tâches enregistrées

### ⏱️ Timer Pomodoro

Le timer Pomodoro offre la possibilité de travailler suivant un cycle de 25 minutes d'activité suivies de 5 minutes de pause. Cette méthode est particulièrement connue pour son efficacité.

- **/pomodoro \<cycle\>**  
Démarre un timer suivant la méthode de pomodoro :
    - cycle : défini le nombre de cycle 25min / 5min à répéter

### 🎮 Gamification
L'implémentation de la gamification a pour but premier de rendre notre service ludique dans un milieu strict et rigoureux que sont les études.  

- **/xp**  
    - Permet à l'utilisateur de traquer son rank, ses points d'xp totaux et les 5 dernières modifications de son score

Barème des ranks: 

- [0-99] : Novice
- [100-299] : Apprenti
- [300-599] : Étudiant
- [600-999] : Chercheur
- [1000-1500] : Expert
- [1500 et +] : Maître

Barème des gains/malus: 

- -30XP : Tâche non terminée à l'heure
- +50XP : 1 cycle de 30 minutes de pomodoro accompli

### 📚 Résumer

Grâce au modèle "ministral-3:8b" muni d'un pré-prompt conditionnant le LLM à fournir un résumé pédagogique, l'élève peut entrer un cours et en obtenir une synthèse. Étant français le modèle de mistral est particulièrement bien adapté à notre situation puisqu'il s'agit de traiter des textes écrits en cette langue. Finalement, l'implémentation de chunking évite toute erreur liée à l'envoi d'un message trop long.

- **/résumer \<texte\>** 
Génère le résumé du texte entré 
    - texte : cours à synthétiser

### 👨‍🏫 Professeur et Gestion du cache

L'utilisation du modèle "llama3.1:8b" assure un résultat satisfaisant mais aussi et surtout rapide grâce à sa légèreté de 4.9GB. Muni d'un pré-prompt, le modèle est conditionné pour répondre de la même manière que le ferait un professeur. Son but est de fournir des explications détaillées et prouvées tout en mettant les notions importantes en valeur. Le LLM est conçu pour ne pas répondre aux questions touchant aux domaines sensibles tels que les religions, les actions illégales ou encore la sexualité.

- **!professeur \<question\>**  
Permet d'entamer une conversation avec un chatbot jouant le rôle de professeur.
    - question : question fournie au LLM et à laquelle il doit répondre

Afin d'implémenter une mémoire au LLM, nous sauvegardons les 6 dernières conversations de l'utilisateur en cache selon la pipeline suivante :

```mermaid
graph TD
    %% Entrée Utilisateur
    Start((Question Utilisateur)) --> CheckCleaning{Nettoyage en cours ?}
    
    %% Vérification du statut
    CheckCleaning -- Oui --> Error[Message: Réessayer plus tard]
    CheckCleaning -- Non --> CheckPath{Dossier User existe ?}

    %% Initialisation du dossier
    CheckPath -- Non --> CreateDir[Créer ./cache/interactions/ID_USER/]
    CreateDir --> GetFiles
    CheckPath -- Oui --> GetFiles[Lister fichiers .txt]

    %% Rotation du cache (Limite de 6)
    GetFiles --> CheckLimit{Nombre fichiers == 6 ?}
    CheckLimit -- Oui --> RemoveOldest[Supprimer le fichier le plus ancien]
    RemoveOldest --> CreateNew
    CheckLimit -- Non --> CreateNew[Déterminer l'ID du nouveau fichier]

    %% Création de l'interaction
    CreateNew --> WriteQuestion[Écrire interactionN.txt : QUESTION]

    %% Gestion du Contexte (Prompt)
    WriteQuestion --> ContextLoad{Nb fichiers == 1 ?}
    ContextLoad -- Oui --> SimplePrompt[Prompt sans historique]
    ContextLoad -- Non --> FullPrompt[Charger les N-1 fichiers précédents dans contexte]

    %% Appel IA et Sauvegarde
    SimplePrompt --> AI[Appel llama3.1]
    FullPrompt --> AI
    AI --> SaveResponse[Append RÉPONSE dans interactionN.txt]
    SaveResponse --> SendDiscord[Envoi messages par morceaux]

    %% Processus de Nettoyage (Tâche de fond)
    subgraph Tâche de Fond : 4h00 du matin
        Timer(Chaque jour à 4h00) --> SetCleaning[is_cleaning = True]
        SetCleaning --> ScanFiles[Parcourir tous les fichiers du cache]
        ScanFiles --> CheckAge{Age > 24h ?}
        CheckAge -- Oui --> DeleteFile[Supprimer le fichier]
        CheckAge -- Non --> KeepFile[Conserver]
        DeleteFile --> Finished[is_cleaning = False]
        KeepFile --> Finished
    end
```

Comme remarqué ci dessus, nous respectons les piliers du RGPD en matière de conservation des données. En effet, chaque jour à 4h du matin un nettoyage et programmé. Chacune des interactions sont vérifiées et si celle-ci date de plus de 24h, alors elle est supprimée.

De plus, nous offrons à l'utilisateur un contrôle total sur ses données par l'intermédiaire d'interactions manuelles:

- **/données_accéder**
Envoie l'intégralité des données de l'utilisateur en cache via un fichier zip transmis en MP.

- **/données_nettoyer**
Supprime l'intégralité des données de l'utilisateur mises en cache pour créer la mémoire du chatbot.

---