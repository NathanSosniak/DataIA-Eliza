# Ethics

## 1. Introduction
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pour rappel, **StudAI** est un chatbot discord ayant pour vocation de booster les résulats scolaires des lycéens et des étudiants. En effet, soumis à de nombreuses distractions digitales ou parfois débordés par le travail, les élèves font face au problème majeure qu'est la **procrastination**. Face à cela, notre objectif est d'apprendre à vivre avec les applications numériques qu'utilisent les étudiants au quotidien mais d'en transformer leur usage afin de leur apporter une dimension **utile**.

## 2. Description du système
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Afin d'apporter une plus-value à nos utilisateurs dans leur parcours scolaires nous implémenterons plusieurs fonctionnalités répondant chacune à ces différents objectifs : gain de temps, organisation, apprentissage ludique, ergonomie, interactivité et conseils.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Notre produit comportera donc :
- Coach anti-procrastination
- Générateur de résumés
- Système de révision intelligent
- Gestionnaire de planning collaboratif
- Assistant oriantation et carrière

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Afin d'utiliser nos solutions proposées, les étudiants initierons l'interaction avec notre chatbot via l'entrée de commandes et/ou dialogues qui par la suite offrirons la possibilité d'être notifié. D'autres formes de communication entre l'élève et le bot pourront avoir lieux, comme la génération de QCM interactifs inclus dans le système de révision intelligent.

## 3. L'importance d'une analyse éthique
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;La création d'un service numérique interactif implique plusieurs responsabilités afin de garantir un produit éthiquement viable. En effet, l'Europe est encadrée par le **RGPD**, Règlement Général sur la Protection des Données, qui impose plusieurs normes concernant le traitement des données utilisateurs :
- **Accès :** l'utilisateurs doit pouvoir accéder à l'intégralité de ses données,
- **Portabilité :** l'utilisateurs peut récupérer l'intégralité de ses données et les transmettre à une entité,
- **Effacement :** l'utilisateur peut effacer ses données,
- **Rectification :** l'utilisateur peut modifier ses données,
- **Opposition :** l'utilisateur peut s'opposer à ce que ses données soient diffusées, transmises ou conservées.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;De plus, de par la tendance d'un chatbot à projeter des traits humains tels que l’expérience, la compréhension sémantique ou les sentiments, il est nécessaire de comprendre les enjeux qu'implique cette mince frontière entre l'outil et l'humain. En effet, lorsque les utilisateurs attribuent à tort des capacités humaines (compréhension, émotions, intelligence) à un programme informatique pourtant très simple, on appelle ce phénomène psychologique **"l'effet ELIZA"**.

## 4. Analyse des risques éthiques

### 4.1 Effet ELIZA et Chatbot psychosis
**Risques :** 
- Surconfiance dans la machine :  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Les utilisateurs peuvent croire que l'IA comprend vraiment le texte transmis alors qu'il s'agit en réalité uniquement d'un algorithme sans réel cheminement pensée.  

    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**Impact :** Prendre les résultats du chatbot comme **verité absolue** et délaisser complètement la réalité. Dans notre cas, il pourrait s'agir de délaisser complètement le cours original pour à la place recourir uniquement au résumé généré.

- Attachement émotionnel :  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Certaines personnes "fragiles mentalement" peuvent développer une affection en vers le bot ce qui peut entrainer : dépendance, isolement social et confusion entre l'outil et l'humain.

- Détachement avec la réalité :  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Un chatbot mal conçu peut dans ses réponses renforcer ou valider une croyance erronée menant à une mauvaise prise décision.

**Solutions :**  
- Transparence : 
    - Il est explicitement dit à l'utilisateur que l'outil est un réalité un algorithme informatique sans émotions, pensée et opinion.
    - Indiquer que les erreurs sont possibles et que l'outil et un plus et non une substitution de la réalité.
    - Design et ton robotique, usage limité des mots à connotation sentimentale et des émojis, le tout ayant pour but d'être au plus loin d'une interaction de type humain. La gamification va notamment permettre de donner une dimension de jeux-vidéos plutôt que de conversation

### 4.2 Vie privée, protection et gestion des données
**Données collectées :**
- Emploi du temps (tâches, habitudes)
- L'ensemble du contenu des messages (cours, informations personnelles, opinion, brouillon, etc)
- Activité Discord
- Identité liée au profil Discord

**Risques :**
- Transparence avec les utilisateurs :  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Les utilisateurs peuvent s'inquiéter concernant la quantité de données collectées et leur utilisation. Ils peuvent être amenés à douter de nos mesures mises en place afin de garantir la vie privée.
- Fuite des données :  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Les données utilisateurs peuvent être sujettes au cyber-attaques ou au vol en interne du côté de l'équipe de développement.
- Vente des données :  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;En cas de fuite, les données utilisateurs peuvent être utilisées à des fins commerciales telles que la ventes et/ou la génération de publicité ciblées.

**Solution :**
- Respecter les 6 pilliers du RGPD :  
    1. Ne collecter que les données nécessaire pour atteindre notre objectif,
    2. Être transparent sur les données qui sont collectées et leur usage. Il est interdit d'utiliser les données des clients à leur insu,
    3. Offrir aux utilisateurs le droit de consultation, de rectification, de suppression et d'opposition concernant leurs données. Ces droits doivent pouvoir s'exercer par voie électronique,
    4. Fixer des durées de conservation car les données ne peuvent pas être stockées indéfiniment,
    5. Assurer la sécurité informatique et physique des données,
    6.  Inscrire le respect de la conformité dans une démarche continue. Sensibiliser les développeurs aux mesures de sécurité et vérifier qu'elles n'aient pas changé.

### 4.3 Désinformation et fiabilité
**Risques :**
- Apprentissage incorrect :   
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Le chatbot peut générer des résumés et des quizs erronés ou des explications simplifiées à l'excès.  
=> l'étudiant apprend faux sans s'en rendre compte 

    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Le contenu peut ne pas être généré dans une optique académique si les réponses ne s'appuient pas sur des ressources pédagogiques et des programmes officiels.

- Illusion de compétence :   
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;L'étudiant peut croire qu'il a compris une notion car le texte est générer de manière fluide et avec un ton convaincant.

**Solutions :**
- Préciser que l'outil "StudAI" est un LLM tirant ses informations de sources diverses, à afficher, et qu'il faut se renseigner sur leur crédibilité.
- Mentionner le fait que le chatbot est algorithme informatique pouvant être sujet aux erreurs de développement
- Augmenter la fiabilité des informations :
    - Connecter le chatbot à une base de connaissances fiables,
    - Procéder en deux étapes : générer puis vérifier le contenu générer.
- Gestion de l'incertitude en cas de manque de sources crédibles avec l'implémentation d'expressions du type : "Je ne suis pas certain ...".

### 4.4 Dépendance et usage excessif
**Risques :**
- Cultiver la fainéantise :  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Le chatbot peut involontairement encourager le bachotage au lieu de la compréhension en proposant des résumés et quizs trop pauvres et des techniques d'apprentissage non adaptées à certains profils. 

- Triche indirecte :  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Le chatbot pourrait faire les devoirs de l'étudiant à sa place et entraîner des risques académiques pour lui.

**Solutions :**
- Limiter les fonctionnalités du chatbot aux objectifs de développement fixés dans le fichier [Concept.md](./Concept.md). Ces features ont été pensées pour augmenter la productivité de l'élève et non le remplacer.

### 4.5 Biais algorithmiques
**Risques :**
- Manque de diversité dans les réponses :  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Le chatbot pourrait, peu importe le contexte/contenu, proposer le même résultat si le modèle est mal entraîner. Cela serait par exemple observable dans les choix d'orientation et de carrière proposés par notre assistant. 

- Problème de neutralité dans les propos :  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Le chatbot doit être impartial dans ses réponses notamment lorsque celles-ci abordent des questions sociales et culturelles. Pour un cours fourni, le résumé généré doit être conforme l'enjeu du texte original sans mettre en avant une opinion si présente.

**Solutions :**
- Choisir un modèle adapté et dans le cas échéant, le changer.

- Tester le chatbot pendant son développement :   
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Mettre en place des tests scénariser et comparer les réponses afin de répérer les problèmes de subjectivité et de réponses redondantes.

- Proposer plusieurs options au lieu d'une seule et laisser le choix à l'utilisateur.

- Définir des règles explicites :
    - Interdiction de jugements de valeur,
    - obligation de rester descriptif et informatif

## 6. Conclusion
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Plusieurs **enjeux éthiques** sont à prendre en compte dans le but de proposer **une expérience utilisateur saine**. Cela passe par exemple par la mise en évidence du caractère algorithmique du chatbot afin de clairement le distinguer d'un personnage humain. Il faut ensuite être en mesure d'assurer la sécurité des données vis-à-vis des normes fixées par le RGPD. Enfin, les solutions proposées par notre services doivent chacune être bénéfiques à l'étudiant en question, que ce soit par la transmission d'informations fiables et informatives ou la limitation des risques d'addiction.