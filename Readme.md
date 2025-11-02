# 🤖 Système Multi-Agents de Support Technique Intelligent ( A intégrer avec une API Jira si disponible)

Ce projet met en œuvre un **système d’agents IA collaboratifs** capable d’analyser, classifier et résoudre automatiquement des problèmes techniques.  
Il s’appuie sur le framework **Agno**, le modèle **xAI Grok-2**, et une interface **Streamlit** interactive sous forme de chatbot.

---

## 🚀 Objectif du projet

Fournir un **assistant intelligent de support technique** qui peut :
- Identifier automatiquement la nature d’un problème (code, réseau, base de données…)
- Rechercher les causes probables dans une **base de connaissances interne**
- Générer une **explication complète et une solution** claire
- S’intégrer facilement à une **API Jira** (si disponible) pour créer ou résoudre des tickets automatiquement

---

## 🧩 Architecture Technique

### 🏗️ Structure globale

tech_support_agent/
│
├── app.py # Interface Streamlit (chatbot)
├── config.py # Initialisation du modèle et de la KB
├── agents/
│ ├── classifier_agent.py # Classifie la catégorie du problème
│ ├── searcher_agent.py # Recherche des cas similaires / causes
│ └── explainer_agent.py # Rédige la réponse finale détaillée
│
├── knowledge_base/
│ └── knowledge_base.md # Base de connaissances simulée (30 cas)
│
├── .env # Contient la clé API xAI (Grok)
└── requirements.txt # Dépendances



---

## ⚙️ Technologies Utilisées

| Composant | Rôle |
|------------|------|
| **Python 3.11+** | Langage principal |
| **Agno** | Framework multi-agents |
| **xAI (Grok-2)** | Modèle LLM de raisonnement |
| **Streamlit** | Interface utilisateur (chatbot) |
| **dotenv** | Chargement sécurisé de la clé API |
| **Markdown KB** | Simulation d’une base de tickets techniques |
| *(Optionnel)* **Jira API** | Intégration future pour gestion des tickets |

---

## 🧠 Agents et Rôles

| Agent | Description | Entrées / Sorties |
|--------|--------------|------------------|
| 🧩 **ClassifierAgent** | Identifie la catégorie du problème (Python, réseau, SQL, etc.) | Entrée : question utilisateur → Sortie : catégorie |
| 🔍 **SearcherAgent** | Cherche dans la Knowledge Base des cas similaires ou des causes connues | Entrée : catégorie + question → Sortie : contexte utile |
| 🧠 **ExplainerAgent** | Rédige la réponse finale avec explications, diagnostic et recommandations | Entrée : catégorie + contexte → Sortie : réponse détaillée |
| 🤖 **SupportTeam** | Orchestre les agents pour produire la réponse finale structurée | Entrée : question utilisateur → Sortie : réponse finale |

---

## 💬 Interface Chatbot

L’interface est développée avec **Streamlit**, offrant une expérience similaire à ChatGPT.  
Elle permet à l’utilisateur :
- De poser une question librement
- De voir les échanges entre les agents
- D’obtenir une **réponse finale formatée** :

1️⃣ Catégorie du problème
2️⃣ Informations contextuelles pertinentes
3️⃣ Diagnostic et solution détaillée
4️⃣ Recommandations pratiques



---

## 🧩 Workflow du Système

Utilisateur → ClassifierAgent → SearcherAgent → ExplainerAgent → SupportTeam → Réponse finale



### Étapes clés :
1. **Analyse de la requête** : classification du problème.
2. **Recherche interne** : exploration de la Knowledge Base Markdown.
3. **Synthèse & rédaction** : explication détaillée par Grok-2.
4. **Affichage utilisateur** : format clair et structuré dans le chatbot.

---

## 📚 Knowledge Base (Simulation)

Le fichier `knowledge_base.md` contient environ **30 cas réels simulés**, répartis selon les catégories :
- ⚙️ Erreurs Python & Pandas  
- 🌐 Problèmes réseau et performance  
- 🗃️ Erreurs SQL et base de données  
- 💻 Dysfonctionnements d’applications  
- 🔒 Problèmes d’authentification et API  

Chaque cas inclut :
- Le symptôme  
- La cause probable  
- Une solution validée  
- Une recommandation préventive

---

## 🧪 Scénarios de Test

### 🧮 **Scénario 1 — Python : Erreur de conversion CSV**
**Question :**  
> « Quand j’exécute mon script Python, j’obtiens l’erreur  
> `ValueError: could not convert string to float`  
> quand je charge un fichier CSV avec pandas. Comment la corriger ? »

**Résultat attendu :**
1️⃣ Catégorie : Erreur Python (Type Conversion)
2️⃣ Contexte : pandas.read_csv() rencontre des valeurs non numériques
3️⃣ Diagnostic : une colonne contient du texte mélangé à des nombres
4️⃣ Solution : utiliser pd.to_numeric(errors='coerce') ou nettoyer le CSV
5️⃣ Recommandation : vérifier les types via df.dtypes avant traitement



📸 **Illustration du scénario :**  
![Erreur Python CSV](./1.PNG)

---

### 🌐 **Scénario 2 — Réseau : Temps de réponse lent**
**Question :**  
> « Mon application Flask met 30 secondes à répondre après le déploiement sur Render. Avant, c’était instantané. Pourquoi ? »

**Résultat attendu :**
1️⃣ Catégorie : Problème Réseau / Déploiement
2️⃣ Contexte : cold start du conteneur sur Render, surcharge ou latence réseau
3️⃣ Diagnostic : processus de démarrage long, dépendances non mises en cache
4️⃣ Solution : activer keep-alive, optimiser WSGI et logs d’accès
5️⃣ Recommandation : utiliser un monitoring APM pour mesurer la latence



📸 **Illustration du scénario :**  
![Problème Réseau Render](./2.PNG)

---




### Points Forts du Projet
✅ Architecture multi-agents modulaire

🧠 Intégration LLM avancée (Grok-2)

📚 Knowledge base enrichissable

💬 Interface chatbot moderne avec Streamlit

🔗 Extension possible vers Jira ou une API interne

⚡ Réponses détaillées et structurées, prêtes à l’action
---

### 🧪 Lancer le Projet Localement

git clone https://github.com/username/tech_support_agent.git
cd tech_support_agent
pip install -r requirements.txt
streamlit run app.py
---

## 👨‍💻 Auteur
### Bennis Abdelhak
Étudiant en Informatique et Réseaux — passionné d’IA, d’automatisation et de systèmes intelligents.

## 🔗 Intégration Jira (Futur Plan )

Le système est prêt à se connecter à une **API Jira REST**.  
Une fois activée, il pourra :
- Créer automatiquement un ticket lors d’une erreur critique,
- Renseigner la catégorie, la cause et la solution générée,
- Assigner le ticket à une équipe ou développeur précis.

```python
# Exemple d’intégration future
from jira import JIRA

jira = JIRA(server="https://entreprise.atlassian.net", basic_auth=("email", "token"))
jira.create_issue(project="SUP", summary="Erreur Python - Conversion CSV", description=response, issuetype={'name': 'Bug'})





