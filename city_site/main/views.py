from django.shortcuts import render

from django.http import HttpResponse

nav_menu = """
<div style="background: #eee; padding: 10px; margin-bottom: 20px;">
    <strong>МЕНЮ:</strong>
    <a href="/">Главная</a> | 
    <a href="/news/">Новости</a> | 
    <a href="/management/">Руководство</a> | 
    <a href="/facts/">Факты</a> | 
    <a href="/contacts/">Контакты</a> | 
    <a href="/history/">История</a>
</div>
"""

def home(request):
    return HttpResponse(f"{nav_menu}<h1>Добро пожаловать в Наш Город!</h1><p>Главная страница</p>")

def news(request):
    return HttpResponse(f"{nav_menu}<h1>Новости города</h1><p>Свежие события и происшестви</p>")

def management(request):
    return HttpResponse(f"{nav_menu}<h1>Руководство</h1><p>Мэр и администрация</p>")

def facts(request):
    return HttpResponse(f"{nav_menu}<h1>Интересные факты</h1><p>Население: 1 млн. Год основания: 2 сентября 1794 г</p>")

def contacts(request):
    return HttpResponse(f"{nav_menu}<h1>Контакты</h1><p>Телефон: 123-45-67. Email: city@gmail.com</p>")


def history(request):
    sub_menu = """
    <p><em>Разделы истории: 
        <a href="/history/people/">Известные люди</a> | 
        <a href="/history/photos/">Фотографии</a>
    </em></p>
    """
    return HttpResponse(f"{nav_menu}<h1>История города</h1>{sub_menu}<p>Общая историческая справка</p>")

def history_people(request):
    return HttpResponse(f"{nav_menu} <a href='/history/'>&larr; Назад к истории</a> <h1>Известные люди</h1><p>Поэты, художники, герои</p>")

def history_photos(request):
    return HttpResponse(f"{nav_menu} <a href='/history/'>&larr; Назад к истории</a> <h1>Фотоархив</h1><p>Старые снимки улиц</p>")
