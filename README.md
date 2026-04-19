# Online Courses System

## Описание
Система онлайн-курсов с пользователями, профилями и курсами

## Модели
- User
- Profile (1:1)
- Course (1:N)
- Enrollment (N:N)

## Связи
- User ↔ Profile (1:1)
- User → Course (1:N)
- User ↔ Course (Many-to-Many)

## Запуск
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

python scripts/demo.py