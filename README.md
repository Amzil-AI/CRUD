# CRUD — Site web Django MVC (IAWARE)

Lab **séquence 2** et **projet d'expertise option B** — Programmation Web : Python avancé & Cassandra.

**Dépôt GitHub :** [github.com/Amzil-AI/CRUD](https://github.com/Amzil-AI/CRUD)

## Stack

- **Python** · **Django 5** · **SQLite** (ORM)
- Pattern **MVC/MTV** : modèle `Resource`, vues, templates, admin
- Opérations **CRUD** complètes (Create, Read, Update, Delete)

## Démarrage

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Ouvrir [http://127.0.0.1:8000/](http://127.0.0.1:8000/) — interface liste / créer / modifier / supprimer.

Admin (optionnel) :

```bash
python manage.py createsuperuser
# http://127.0.0.1:8000/admin/
```

## Pousser vers GitHub

```bash
git init
git remote add origin https://github.com/Amzil-AI/CRUD.git
git add .
git commit -m "Add Django CRUD MVC lab for Python web course"
git push -u origin main
```

© IAWARE · Dhiya Lecheheb · 2026
