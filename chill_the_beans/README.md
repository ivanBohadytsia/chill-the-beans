# Chill The Beans website

A starter Django website for the real Chill The Beans coffee house. The interface is in English and includes Home, Our Menu, Our Locations, About Us and Contact pages.

## Run in PyCharm (Windows)

1. Extract the `chill_the_beans` folder somewhere on your computer.
2. Open PyCharm → **Open** → choose the `chill_the_beans` folder.
3. Open the PyCharm Terminal and run:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations core
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

4. Open http://127.0.0.1:8000/ in your browser.
5. Admin panel: http://127.0.0.1:8000/admin/

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

## Content management

Use the admin panel to add menu categories, dishes, photos, prices, store details, opening hours, Google Maps links, contact information and the brand story. The current menu preview and store list contain only provisional information from the supplied screenshots. Confirm details with the business before publishing.

## Before public launch

- Replace the development `SECRET_KEY` with an environment variable.
- Set `DEBUG = False` and configure `ALLOWED_HOSTS`.
- Use HTTPS and a production-ready database/hosting setup.
- Confirm every menu item, price, address, opening time, phone number and email with the owner.
- Use only photos and brand assets the business has permission to publish.
- Configure `STATIC_ROOT`, run `python manage.py collectstatic`, and configure media storage.

The site does not implement online ordering or payments.
