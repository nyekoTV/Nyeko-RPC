# ✨ Nyeko RPC

Une application permettant de créer facilement une activité personnalisée sur Discord grâce au système Rich Presence.

## 🚀 Fonctionnalités

- Activité Discord personnalisée
- Texte principal personnalisable
- Sous-texte personnalisable
- Sauvegarde de l'Application ID
- Interface moderne
- Avatar personnalisable
- Statut actif / inactif
- Fenêtre redimensionnable
- Support Discord Rich Presence

## 📸 Aperçu

Créez rapidement votre propre activité Discord :

- Nom personnalisé
- Texte principal
- Sous-texte
- Image Rich Presence
- Timer automatique

## 📦 Installation

### Télécharger l'exécutable

Téléchargez la dernière version depuis les Releases GitHub.

### Lancer depuis les sources

```bash
pip install -r requirements.txt
python custom_rpc_app.py
```

## 🔧 Configuration Discord

### 1. Créer une application Discord

Rendez-vous sur :

https://discord.com/developers/applications

- Cliquez sur **New Application**
- Donnez un nom à votre application
- Cliquez sur **Create**

### 2. Récupérer l'Application ID

Dans :

```text
General Information
```

Copiez :

```text
Application ID
```

### 3. Configurer Nyeko RPC

- Collez l'Application ID dans le logiciel
- Cliquez sur **Sauvegarder l'Application ID**
- Configurez votre activité
- Cliquez sur **Lancer / Modifier l'activité**

## 🖼️ Ajouter une image Discord

Dans le portail Discord :

```text
Rich Presence
└── Art Assets
```

- Ajoutez une image
- Donnez-lui un nom
- Utilisez ce nom dans le champ IMAGE DISCORD

Exemple :

```text
avatar
```

## ⚠️ Important

- Discord doit être ouvert.
- Chaque utilisateur doit utiliser son propre Application ID.
- Le logiciel doit rester ouvert pour maintenir l'activité.
- Ne partagez jamais votre Token Discord.

## 🛠️ Technologies

- Python
- CustomTkinter
- PyPresence
- Pillow

## ❤️ Auteur

Développé par Nyeko.