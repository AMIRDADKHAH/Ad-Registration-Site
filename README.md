# Ad Registration WebSite and API

Designed a website and RESTful API for managing advertisements, users, and categories, featuring JWT-based authentication. Built using Django and Django Rest Framework.


# Guide
- [Structure](#structure)
- [Database schema](#database-schema)
- [Screenshots of site](#screenshots-of-site)
- [Features](#features)
- [technologies](#technologies)
- [environment variables](#environment-variables)
- [setup](#setup)
    - [Clone the repository](#clone-the-repository)
    - [Create a virtual environment](#create-a-virtual-environment)
    - [Activate the virtual environment](activate-the-virtual-environment)
    - [Install dependencies](#install-dependencies)
    - [Create database](#create-database)
    - [Run project](#run-project)
- [API documention](#api-documention)
- [How to work with ads forms?](#how-to-work-with-ads-forms)
    - [Work with form api](#work-with-form-api)
- [Developer](#developer)


---

## structure
```
├───account_app             # account_app
|   ├───api                     # account api
|   │   │   serializers.py
|   │   │   urls.py
|   │   │   views.py
|   |   |
│   ├───templates
│   │   └───account_app
|
├───ad_app                  # ad_app
|   ├───api                     # ad api
|   │   │   permissions.py
|   │   │   serializers.py
|   │   │   urls.py
|   │   │   views.py
|   │
|   ├───templates
|   │   └───ad_app
|
├───Ad_Registration_Site
│    |   settings.py
│    |   urls.py
|
├───context_processors      # context processors
|
├───home_app
│   ├───templates
│   │   └───home_app
│   ├───templatetags        # templatetags
│   │       filters.py
|
├───media                   # media files
│   └───ads
|
├───statics                 # static files
│   ├───css
│   ├───img
│   └───js
├───templates               # main template
```



## Database schema
![failed load](docs/db_schema.svg)


## screenshots of site

**Home pages:**
![failed load](docs/home_page.png)
---
![failed load](docs/home_page2.png)
---
**Detail page:**
![failed load](docs/detail_page.png)
---
**Ads of user page:**
![failed load](docs/ads_of_user_page.png)
---
**One form of category for register page:**
![failed load](docs/one_form_page.png)
---
## features
- User registration and authentication
- JWT authentication
- User profile
- Advertisement management (Create, Read, Update, Delete)
- Option to upload up to three photos
- Category management
- Display ads for each category
- Search Ads
- Dynamic form for posting ads based on category
- PostgreSQL database



## technologies
- Python 3.14
- Django 6
- Django REST Framework
- django-cleanup
- django-multiselectfield
- Simple JWT
- Pillow
- PostgreSQL
- HTML
- CSS
- Javascript



## environment variables
Create a `.env` file based on `.env.example` and configure the required environment variables.

Generate a new Django secret key using in settings:
```bash
python manage.py shell
```

and:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```



## setup
### Clone the repository

```bash
git clone <repository-url>
```

```bash
cd project-name
```

### Create a virtual environment
```bash
python -m venv venv
```

### Activate the virtual environment

### Windows
```bash
venv\Scripts\activate
```

### Linux / macOS
```bash
source venv/bin/activate
```

### Install dependencies
```bash
pip install -r requirements.txt 
```

### Create database
in the folder of project:
```bash
python manage.py migrate
```

### Run project
```bash
python manage.py runserver
```

## API documention
Swagger:
`/api/swagger/`


## How to work with ads forms?
In this project, a model named "Type" is used to avoid creating separate forms for each category.

Each record of this model links to one or more categories and maintains a list of fields to be displayed in the ad submission form.

Thus, when a user selects a category:

1. The category fields are retrieved from the Type model.
2. The ad submission form is generated dynamically.
3. Only the category fields selected by the user are included.

### work with form api
Get the fields of category with this api url:
`/api/v1/ad/category/form/<int:id>`

id: id of category

---


## Developer
### Created by [AMIR AD](https://github.com/AMIRDADKHAH)