# 💳 Wallet - Service de gestion de portefeuille numérique

> Projet Python réalisé dans le cadre de la formation Python pour les débutants.  
> Mise en pratique des notions de développement backend, de structuration d'API et de gestion de données avec Python.

- **Formateur :** Arnaud ADJIMON F.
- **Présentatrice :** ALLI Halimat Adedoyin
- **Organisme :** QAVAA INNOVATE
- **Lien GitHub :** `https://github.com/halimatal04-coder/portefeuille-projet-final`

---

## 💡 Contexte du projet

**Wallet project** est une API REST qui simule les services d'un portefeuille numérique : création d'un compte client, ouverture d'un compte bancaire numérique (`Courant` ou `Épargne`) et gestion du portefeuille (dépôts, retraits, transactions et virements entre comptes).

---

## 🛠 Stack technique

- **Backend :** Python, FastAPI
- **Base de données :** SQLite (fichier local)
- **Authentification :** JWT (Access & Refresh Tokens), `bcrypt` (hashage des mots de passe)
- **Outils :** client HTTP (`httpx`) pour les appels aux services externes de conversion de devises

---

## 🚀 Fonctionnalités clés

### 1. Authentification sécurisée
- **Connexion et sécurité client :** validation des champs et mots de passe hashés avec `bcrypt` avant stockage.
- **Jetons d'accès :** authentification via JWT (Access & Refresh Tokens).

### 2. Gestion des comptes clients et bancaires (CRUD)
- **Création :** ouverture d'un compte client et d'un compte numérique (`Courant` ou `Épargne`).
- **Lecture :** récupération de la liste des comptes et consultation détaillée d'un compte (client et bancaire).
- **Mise à jour :** modification des informations du compte client.
- **Suppression :** suppression d'un compte.

### 3. Opérations et transactions
- Gestion des mouvements sur le portefeuille (dépôts, retraits, virements entre comptes et conversion de devises).

---

## ⚙️ Installation, configuration et démarrage

### Prérequis
- Python 3.13.1 ou supérieur

### 1. Cloner le projet et activer l'environnement virtuel

```bash
git clone [https://github.com/halimatal04-coder/portefeuille-projet-final.git](https://github.com/halimatal04-coder/portefeuille-projet-final.git)
cd portefeuille-projet-final

# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
```
**Lien GitHub** : [halimatal04-coder](https://github.com/halimatal04-coder/portefeuille-projet-final)