# TrackHub API
Каталог музыкальных треков на Django REST Framework. API поддерживает полный CRUD, фильтрацию по параметрам и массовые операции над ресурсами.

## Технологии
- Django 4.2.x
- Django REST Framework
- drf-spectacular (OpenAPI/Swagger)

## Запуск
```bash
python -m venv venv
source venv/Scripts/activate  # для Git Bash / Linux
# venv\Scripts\activate  # для CMD/PowerShell
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver