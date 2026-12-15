# StockFresco

StockFresco is an inventory web app for a produce store. I built it while learning web development, drawing on my experience working as a cashier, where tracking stock by hand was slow and error-prone. Anyone can see the product list; logged-in staff can add, update and delete products.

## Features

- Public product list rendered on the server with Django templates
- Add, update and delete products (full CRUD) with POST forms and CSRF protection
- Login and logout: only logged-in users can change the inventory
- Django admin panel for products and users
- Shared base template and static files (CSS and logo)

## Tech stack

- Python 3.10 and Django 5.2
- PostgreSQL
- HTML and CSS (Flexbox)

## Run it locally

1. Clone the repository and create the virtual environment:

   ```bash
   git clone https://github.com/Yadahiferencial/stockfresco.git
   cd stockfresco
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Create a PostgreSQL database owned by your Linux user:

   ```bash
   sudo apt install -y postgresql
   sudo service postgresql start
   sudo -u postgres createuser $(whoami)
   sudo -u postgres createdb -O $(whoami) stockfresco
   ```

3. In `config/settings.py`, set `USER` inside `DATABASES` to your Linux username.

4. Build the tables, create an admin user and start the server:

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

5. Open http://127.0.0.1:8000/products/
