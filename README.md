# CRUD — Django MVC Web Application (IAWARE)

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.1-green)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

Teaching lab for **Advanced Python & Cassandra (35 h)** — Sequence 2 (Web & CRUD) and **capstone option B** (CRUD MVC website).

**FR :** Application web **Create · Read · Update · Delete** avec Django, ORM SQLite, templates et admin.

---

## Features

| Operation | URL | Description |
|-----------|-----|-------------|
| **List** | `/` | View all `Resource` records |
| **Create** | `/create/` | Add a new resource |
| **Update** | `/<id>/edit/` | Edit an existing resource |
| **Delete** | `/<id>/delete/` | Confirm and delete |

- **Model:** `Resource` (name, category, quantity, active flag)
- **Pattern:** Django MTV (Model · Template · View)
- **Database:** SQLite via Django ORM
- **Admin:** Django admin at `/admin/`

## Quick start

### Prerequisites

- Python 3.10 or newer
- `git` (optional, for clone)

### Install & run

```bash
git clone git@github.com:Amzil-AI/CRUD.git
cd CRUD

python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open **http://127.0.0.1:8000/** — use the UI to create, edit, and delete resources.

### Optional — Django admin

```bash
python manage.py createsuperuser
```

Then visit **http://127.0.0.1:8000/admin/**.

## Project structure

```
CRUD/
├── catalog/              # App: model, views, forms, URLs
│   ├── models.py         # Resource model
│   ├── views.py          # CRUD views
│   └── migrations/
├── crud_project/         # Django settings & root URLs
├── templates/catalog/    # HTML templates (list, form, delete)
├── manage.py
└── requirements.txt
```

## Course context

Part of the **IAWARE** teaching portfolio:

- **Programme:** *Programmation Web et/ou Scientifique — Python avancé et Cassandra*
- **Related labs:** [cassandra-python-lab](https://github.com/Amzil-AI) (CQL + REST) · [APEN](https://github.com/Amzil-AI/APEN) (FastAPI) · [ai-marketing](https://github.com/Amzil-AI/ai-marketing) (Streamlit)

**Instructor:** Dhiya Lecheheb · [LinkedIn](https://www.linkedin.com/in/lecheheb-dhiyaa-aigineer/) · dhiya.lecheheb@iaware.ai

## Clone (SSH)

```bash
git clone git@github.com:Amzil-AI/CRUD.git
```

Use the **Amzil-AI** SSH key configured for `github.com` if you push from this org.

---

© 2026 **IAWARE** · Dhiya Lecheheb
