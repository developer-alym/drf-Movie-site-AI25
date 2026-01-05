from django.contrib.admin.templatetags.admin_list import pagination

1. pip install django
2. pip install djagnorestframework
3. django-admin startproject mysite
4. cd mysite
5. python manage.py startapp movie_app
6. settings.py
    pip install python-dotenv
    .env
    .gitignore
    pip install Pillow
7. models.py  - > multiselectfield
8. python manage.py makemigrations and migrate
9. admin.py
10. python manage.py createsuperuser
11. расширение (admin.py)
12. serializers.py
13. views.py
14. urls.py
15. filter[search['movie_name'], ordering['movie_time', 'created_at'], filter.py -> [country, genre, director, actor]], pagination
16. swagger
17. django-allauth (GitHub-Google)
18. permission - > [IsAuthenticated, IsAuthenticatedOrReadOnly, IsAdminUser, AllowAny]
19. расширение -> serializers.py, views.py жана urls.py -> [List, Detail] - (related_name)
20. permission - > CheckMovieStatus('pro', 'simple')
21. cors
22. pip freeze > requirements.txt
23. DRF Movie -> GitHub'ка жуктойбуз




