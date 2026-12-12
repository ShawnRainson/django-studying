🥋 День 1 — Первый Django-проект
🎯 Цели на сегодня

К концу урока ты должен понимать:

что такое Django;
что такое framework;
зачем Django нужен;
чем Django-проект отличается от приложения;
что делает django-admin;
что делает manage.py;
как создать проект;
из каких файлов состоит проект;
что находится в settings.py;
зачем нужен urls.py;
как запустить сервер;
как остановить сервер.

Сегодня не будем создавать модели, views и templates. Наша задача — понять фундамент Django и структуру проекта.

1. Что вообще такое Django?

Представь, что ты хочешь сделать веб-сайт.

Можно написать всё самостоятельно:

HTTP
↓
обработка запросов
↓
маршрутизация
↓
работа с БД
↓
авторизация
↓
HTML
↓
безопасность

Но это огромное количество работы.

Django — это веб-фреймворк для Python, который предоставляет готовую архитектуру и инструменты для создания веб-приложений.

Условно:

Python
   ↓
Django
   ↓
Web application

Django уже предоставляет механизмы для:

URL-маршрутизации;
обработки HTTP-запросов;
работы с базой данных;
HTML-шаблонов;
авторизации;
административной панели;
безопасности;
форм;
API и многого другого.

Поэтому вместо того, чтобы строить всё с нуля, мы используем готовый фундамент.

2. Что такое framework?

Framework — это каркас приложения.

Представь строительство дома.

Ты можешь:

купить землю
↓
сам спроектировать фундамент
↓
сам сделать стены
↓
сам провести электричество
↓
сам сделать канализацию

А можешь получить готовый каркас и заниматься непосредственно своим приложением.

Django примерно делает второе.

Он говорит:

«Вот тебе структура проекта, вот система URL, вот работа с БД, вот шаблоны, вот админка. Используй их и строй приложение».

3. Django-проект и Django-приложение

Это очень важное различие, поэтому запомни его с самого начала.

Project

Проект — это весь сайт/система целиком.

Например:

my_site
App

Приложение — это отдельная функциональная часть проекта.

Например:

blog
users
shop
forum

Можно представить:

                 Django Project
                      │
        ┌─────────────┼─────────────┐
        ↓             ↓             ↓
      blog          users          shop
       app            app           app

Например, у интернет-магазина:

shop_project
│
├── products
├── users
├── orders
└── payments

Это один Django project, состоящий из нескольких apps.

Пока нам достаточно понимать:

Project — весь проект. App — отдельная функциональная часть проекта.

4. Установка Django

Обычно Django устанавливают через pip.

Сначала активируем виртуальное окружение.

В Windows PowerShell:

.venv\Scripts\Activate.ps1

После этого в терминале должно появиться примерно:

(.venv) PS D:\Django\>

Теперь:

pip install django

Проверить установку можно:

django-admin --version

Если всё хорошо, увидишь версию Django.

5. django-admin

После установки появляется команда:

django-admin

Это инструмент командной строки Django.

Например, с его помощью можно создать проект:

django-admin startproject config

Здесь:

django-admin
    ↓
инструмент Django

startproject
    ↓
команда создания проекта

config
    ↓
название проекта
6. Создаём первый проект

Перейди в папку, где хочешь создать проект.

Например:

cd D:\Django

Создай проект:

django-admin startproject config

После этого появится примерно такая структура:

Django/
│
└── config/
    │
    ├── manage.py
    │
    └── config/
        │
        ├── __init__.py
        ├── settings.py
        ├── urls.py
        ├── asgi.py
        └── wsgi.py

Обрати внимание на интересный момент:

config/
├── manage.py
└── config/
    ├── settings.py
    └── urls.py

Здесь две папки с одинаковым названием.

Это нормально.

Внешняя:

config/

— директория проекта.

Внутренняя:

config/

— Python-пакет с настройками проекта.

Позже мы будем давать приложениям более понятные имена, чтобы структура была нагляднее.

7. manage.py

Это один из самых важных файлов Django-проекта.

Через него мы будем выполнять множество команд:

py manage.py runserver
py manage.py startapp blog
py manage.py makemigrations
py manage.py migrate
py manage.py createsuperuser

То есть:

manage.py — удобная точка управления Django-проектом из терминала.

Условно:

manage.py
    │
    ├── runserver
    ├── startapp
    ├── migrate
    ├── makemigrations
    └── createsuperuser

Не нужно запоминать все команды сейчас. Мы будем знакомиться с ними постепенно.

8. settings.py

Теперь самое интересное.

Открываем:

config/settings.py

Это главный файл настроек Django-проекта.

Там находятся настройки вроде:

SECRET_KEY = ...
DEBUG = True
ALLOWED_HOSTS = []
INSTALLED_APPS = [
    ...
]
DATABASES = {
    ...
}
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"

Пока не нужно запоминать каждую настройку.

Главная идея:

settings.py — место, где находится конфигурация Django-проекта.

9. urls.py

Теперь:

config/urls.py

Это файл, в котором Django определяет маршруты URL.

Например:

urlpatterns = [
    path("admin/", admin.site.urls),
]

Это означает примерно:

если пользователь открыл:

/admin/

↓

Django должен обработать этот URL
через admin.site.urls

То есть:

Browser
   ↓
/admin/
   ↓
urls.py
   ↓
что делать?

Пока у нас есть только стандартный маршрут админки.

Позже мы научимся создавать:

/
 /about/
 /blog/
 /posts/
 /profile/

и связывать их с Python-кодом.

10. __init__.py

В проекте ты увидишь:

__init__.py

Пока достаточно понимать:

Это специальный файл Python, связанный с организацией директории как Python-пакета.

Сам по себе файл может быть пустым.

Не путай его с Django-миграциями.

Это пригодится нам позже, когда появится:

migrations/
    ├── __init__.py
    └── 0001_initial.py
11. asgi.py и wsgi.py

На первых этапах тебе практически не придётся с ними работать.

Их задача связана с тем, как Django-приложение взаимодействует с сервером приложений.

Пока достаточно:

asgi.py → ASGI
wsgi.py → WSGI

Не нужно сейчас заучивать, что такое ASGI и WSGI.

Мы вернёмся к этому, когда будем говорить о deployment.

12. Запускаем Django

Находясь там, где находится manage.py, выполняем:

py manage.py runserver

Django запустит development-сервер.

В терминале появится примерно:

Starting development server at http://127.0.0.1:8000/

Открываешь браузер:

127.0.0.1:8000

и увидишь стандартную страницу Django.

13. Что сейчас произошло?

Это очень важно понять.

Ты открыл:

Browser
   ↓
127.0.0.1:8000
   ↓
Django development server
   ↓
Django project
   ↓
urls.py
   ↓
ответ
   ↓
Browser

Пока мы не создавали собственную страницу.

Django просто сообщает:

«Проект успешно запущен».

14. Как остановить сервер?

В терминале, где запущен сервер, нажми:

Ctrl + C

Сервер остановится.

Это пригодится тебе постоянно.

🧠 Теперь проверяем понимание
Задание 1

Объясни своими словами:

Что такое Django?

Не надо искать официальное определение. Представь, что объясняешь другу, который знает Python, но никогда не использовал Django.

Задание 2

В чём разница между:

Django Project

и

Django App

Например:

my_site
├── blog
├── users
└── shop

Что здесь project, а что apps?

Задание 3

Посмотри:

config/
│
├── manage.py
│
└── config/
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py

Объясни назначение:

manage.py
settings.py
urls.py
Задание 4

Что произойдёт после команды:

py manage.py runserver

Опиши цепочку от команды до появления страницы в браузере.

⌨️ Практика — создаём проект

Теперь уже работаем руками.

Задача 5

Создай новый Django-проект.

Назови его, например:

mysite

После создания покажи структуру через:

dir

и самостоятельно найди:

manage.py;
внутреннюю папку проекта;
settings.py;
urls.py.
⌨️ Задача 6 — первый запуск

Запусти:

py manage.py runserver

Открой сайт в браузере.

Убедись, что появилась стандартная страница Django.

После этого останови сервер:

Ctrl + C
⭐ Задача 7 — исследовательская

Открой:

settings.py

Найди:

DEBUG = True

и:

INSTALLED_APPS = [
    ...
]

Пока ничего не изменяй.

Попробуй своими словами предположить:

1.

Что, по-твоему, означает:

DEBUG = True
2.

Почему Django хранит список:

INSTALLED_APPS

Как думаешь, зачем ему знать, какие приложения используются в проекте?

Не обязательно ответить правильно — здесь мне как раз интересно увидеть твоё предположение.

🔥 Финальный челлендж

Представь, что ты объясняешь другу следующую структуру:

my_site/
│
├── manage.py
│
└── my_site/
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    ├── wsgi.py
    └── __init__.py

Объясни одним связным рассказом, что здесь находится и для чего нужен каждый важный файл.

Не заглядывай выше в урок. Попробуй восстановить всё из памяти.

🎯 Что должно получиться после Дня 1

К концу занятия ты должен уметь самостоятельно:

установить Django
      ↓
создать project
      ↓
понимать структуру
      ↓
найти settings.py
      ↓
найти urls.py
      ↓
использовать manage.py
      ↓
запустить runserver
      ↓
остановить сервер

Сегодня не гонимся за количеством кода. Наша задача — чтобы ты понимал, что вообще происходит внутри Django.

Когда выполнишь задания, присылай свои ответы + команды/результаты из терминала, и я проверю их как сенсей: отмечу, что понял правильно, где есть пробелы, и дам следующий уровень практики. 🥋🐍

🥋 День 2 — Django Project и Django App
🎯 Цели дня

К концу урока ты должен понимать:

чем Project отличается от App;
зачем Django разделяет проект на приложения;
как создать App через startapp;
из каких файлов состоит App;
зачем нужны apps.py, models.py, views.py, admin.py;
что такое INSTALLED_APPS;
как подключить созданное приложение к проекту;
как проверить, что Django действительно увидел App.
1. 🧠 Ещё раз: Project vs App

Вчера мы определили:

Project — весь Django-проект.
App — отдельная функциональная часть проекта.

Представь интернет-магазин:

shop_project/
│
├── users/
├── products/
├── orders/
└── reviews/

Здесь:

shop_project = Project

А:

users    = App
products = App
orders   = App
reviews  = App

Каждое приложение занимается своей областью.

Например:

users
    ↓
регистрация
авторизация
профили

products
    ↓
товары
категории
цены

orders
    ↓
заказы
корзина
оплата

reviews
    ↓
отзывы
оценки
🧠 Главное

Project отвечает за весь сайт.

App отвечает за конкретную функциональность внутри сайта.

2. 🤔 Зачем вообще разделять сайт на Apps?

Представь, что мы решили написать весь сайт в одном огромном файле:

shop.py

В нём:

регистрация
товары
заказы
отзывы
корзина
админка
...

Через некоторое время получится огромная куча кода.

Django предлагает организовывать проект примерно так:

shop_project/
│
├── users/
├── products/
├── orders/
└── reviews/

Теперь каждая часть имеет своё место.

Это помогает:

организовывать код;
разделять ответственность;
повторно использовать приложения;
проще поддерживать большой проект.
3. 🥋 Создаём первый App

У тебя уже есть проект:

D:\django-studying\mysite

Перейди в него:

cd D:\django-studying\mysite

Проверь:

dir

Ты должен увидеть примерно:

manage.py
mysite/

Теперь создаём приложение.

Например, наше первое приложение назовём:

blog

Команда:

py manage.py startapp blog
Что произошло?

Django создал новую папку:

mysite/
│
├── manage.py
│
├── mysite/
│
└── blog/

То есть теперь:

mysite = Project
blog   = App
4. 🔍 Что находится внутри blog?

Выполни:

dir blog

Ты увидишь примерно:

blog/
│
├── __init__.py
├── admin.py
├── apps.py
├── migrations/
│   └── __init__.py
├── models.py
├── tests.py
└── views.py

Разберём каждый файл.

5. __init__.py
blog/
└── __init__.py

Это специальный файл Python.

Он позволяет Python воспринимать каталог как пакет.

Пока достаточно запомнить:

__init__.py → обозначает Python-пакет.

Обычно тебе практически не придётся его трогать.

6. apps.py

Внутри:

from django.apps import AppConfig


class BlogConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "blog"

Этот файл содержит конфигурацию приложения.

Например:

name = "blog"

говорит:

Это приложение называется blog.

Позже здесь могут появляться дополнительные настройки приложения.

Пока главное:

apps.py
   ↓
конфигурация App
7. models.py 🗄️

Вот этот файл будет для нас очень важным.

from django.db import models

Именно здесь мы будем создавать модели базы данных.

Например, позже:

class Post(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField()

Получится модель:

Post
├── title
└── text

И Django сможет связать её с таблицей базы данных.

Пока запомни:

models.py
    ↓
структура данных / модели
    ↓
база данных

До моделей мы подробно дойдём на следующих днях.

8. views.py 👀

Этот файл связан с обработкой запросов пользователя.

Например:

from django.http import HttpResponse


def hello(request):
    return HttpResponse("Hello Django!")

Здесь:

def hello(request):

создаёт функцию, которая получает HTTP-запрос.

А:

return HttpResponse("Hello Django!")

возвращает ответ.

Получается:

Браузер
   ↓
HTTP request
   ↓
View
   ↓
HTTP response
   ↓
Браузер

С views.py мы подробно будем работать в Дне 3, поэтому сейчас главное понять его назначение.

views.py → логика обработки запросов и формирования ответов.

9. admin.py 🛠️

Этот файл связан с Django Admin.

Например, позже мы сможем зарегистрировать модель:

from django.contrib import admin
from .models import Post

admin.site.register(Post)

После этого модель Post появится в административной панели Django.

То есть:

admin.py
    ↓
Django Admin

Подробно админку разберём позже.

10. tests.py 🧪

Здесь располагаются тесты приложения.

Например, позже мы будем писать:

def test_something():
    ...

Тесты позволяют автоматически проверять:

«Работает ли мой код так, как я ожидаю?»

Подробно тестирование будет намного позже.

Сейчас:

tests.py
    ↓
автоматическая проверка кода
11. migrations/ 🗄️

Ты увидишь:

migrations/
└── __init__.py

Эта папка будет хранить миграции базы данных.

Например, мы создадим:

class Post(models.Model):
    title = models.CharField(max_length=200)

Django сможет создать миграцию, которая описывает изменение структуры базы данных.

Например:

0001_initial.py

Но сами миграции подробно изучим позже.

Пока:

migrations/
    ↓
история изменений структуры базы данных
12. 🧠 Собираем App целиком

Теперь у нас есть:

blog/
│
├── __init__.py
├── admin.py
├── apps.py
├── migrations/
├── models.py
├── tests.py
└── views.py

Можно составить такую карту:

blog
│
├── models.py
│      ↓
│   данные
│
├── views.py
│      ↓
│   обработка запросов
│
├── admin.py
│      ↓
│   админка
│
├── apps.py
│      ↓
│   конфигурация App
│
├── tests.py
│      ↓
│   тесты
│
└── migrations/
       ↓
    изменения БД
13. ⚠️ Но есть одна проблема

Мы создали:

blog/

Но Django пока ещё не знает, что это приложение является частью нашего проекта.

Создать App недостаточно.

Нужно его зарегистрировать.

Для этого существует:

INSTALLED_APPS

из:

mysite/settings.py
14. INSTALLED_APPS

Открой:

mysite/settings.py

Найди:

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

Это список приложений, которые Django знает и использует в проекте.

Добавляем наше:

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    "blog",
]

Теперь:

Project
   │
   ├── встроенные Django Apps
   │
   └── blog ← наше приложение
15. 🧠 Почему blog нужно добавлять в INSTALLED_APPS?

Представь, что у тебя есть телефон и приложение:

blog

Сам факт существования папки ещё не означает, что система использует приложение.

Django должен знать:

«Это приложение является частью моего проекта».

И именно:

INSTALLED_APPS

сообщает Django:

«Вот список приложений, которые используются этим проектом».

16. Можно ли назвать App как угодно?

Технически — да, но название должно быть нормальным Python-именем.

Например:

blog
users
shop
orders
products

Хорошо.

А вот:

my-super-blog

не подходит как обычное имя Python-пакета из-за -.

Также лучше давать приложениям названия, отражающие их назначение.

Например:

users

лучше, чем:

app1

Потому что через полгода ты сразу поймёшь:

users/

а:

app1/

ещё придётся вспоминать. 😄

17. Project может содержать много Apps

Например, реальный проект блога:

my_site/
│
├── manage.py
│
├── my_site/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── blog/
├── users/
├── comments/
└── notifications/

Получается:

                    PROJECT
                       │
        ┌──────────────┼──────────────┐
        ↓              ↓              ↓
      blog           users        comments
       APP             APP            APP

И это очень важная архитектурная идея Django.

18. 🧠 Важное различие

Не путай:

Django Project

и:

Django App

Например:

D:\django-studying\mysite

— это Project.

А:

D:\django-studying\mysite\blog

— это App.

При этом название может сбивать с толку:

mysite/
│
├── manage.py
│
└── mysite/

Здесь верхний mysite — корневая директория проекта, а внутренний mysite — Python-пакет с настройками проекта.

Поэтому на практике часто делают:

myproject/
│
├── manage.py
│
└── config/

или:

myproject/
│
├── manage.py
│
└── myproject/

Главное — смотреть на структуру, а не только на название папки.

🧠 Теперь проверяем понимание

Не подглядывай выше. Ответь своими словами.

Задание 1

У нас:

my_site/
│
├── blog/
├── users/
└── shop/

Что здесь Project, а что Apps?

Задание 2

Почему Django не ограничивается одним большим приложением?

Назови хотя бы две причины, почему удобно разделять проект на Apps.

Задание 3

Что делает команда:

py manage.py startapp blog

Что именно она создаёт?

Задание 4

Соедини файл и назначение:

models.py
views.py
admin.py
apps.py
tests.py

с:

A. Конфигурация приложения
B. Модели и структура данных
C. Тесты
D. Обработка запросов
E. Работа с Django Admin
Задание 5

Мы создали:

blog/

Но забыли добавить:

"blog",

в:

INSTALLED_APPS

Как ты думаешь, почему это может стать проблемой?

⌨️ Практика — теперь код пишешь ты
Задача 6 — создаём App

В своём проекте:

D:\django-studying\mysite

выполни:

py manage.py startapp blog

Затем:

dir

и:

dir blog

Посмотри, что создал Django.

Задача 7 — подключаем App

Открой:

mysite/settings.py

Добавь:

"blog",

в INSTALLED_APPS.

После этого запусти:

py manage.py runserver

Посмотри, есть ли ошибки.

⭐ Мини-челлендж

Не копируя из урока, нарисуй структуру своего проекта примерно так:

mysite/
│
├── manage.py
│
├── mysite/
│
└── blog/

И рядом подпиши:

mysite (внешняя папка) = ?
mysite (внутренняя папка) = ?
blog = ?
manage.py = ?
🔥 Финальный челлендж дня

Представь, что через несколько дней мы строим Django Blog.

Нам нужны:

blog
users
comments

Объясни, почему логично сделать три отдельных App, а не написать всё внутри одного blog.

И главное:

Что делает INSTALLED_APPS и зачем мы добавили туда "blog"?

🥋 Главное на сегодня

Если после Дня 2 в голове останется всего одна схема, пусть будет эта:

              DJANGO PROJECT
                    │
        ┌───────────┼───────────┐
        ↓           ↓           ↓
      blog         users      comments
       APP           APP         APP
        │
        ├── models.py
        ├── views.py
        ├── admin.py
        ├── apps.py
        ├── tests.py
        └── migrations/

Project объединяет приложения.
App реализует конкретную часть функциональности.
INSTALLED_APPS сообщает Django, какие Apps входят в проект.

Теперь твоя очередь, ученик. Отвечай на задания 1–5, а затем покажи результат практики 6–7. 🥋

🥋 День 3 — URLs и Views
🎯 Цели дня

Сегодня ты поймёшь:

что такое URL в Django;
что такое urls.py;
что такое View;
как браузерный запрос проходит через Django;
как связать URL с View;
что такое request;
что такое HttpResponse;
почему urls.py и views.py отвечают за разные вещи;
как сделать несколько страниц;
как подключать URLs приложения к главным URLs проекта.

К концу урока у тебя будет примерно такое:

http://127.0.0.1:8000/
        ↓
      Django
        ↓
    urls.py
        ↓
      View
        ↓
 HttpResponse
        ↓
    Браузер
1. 🧠 Что вообще происходит, когда мы открываем сайт?

Допустим, ты открываешь:

http://127.0.0.1:8000/

Браузер отправляет Django запрос:

«Дай мне страницу по адресу /.»

Django должен понять:

«Какой код должен обработать этот запрос?»

И здесь появляется:

urls.py

Он занимается маршрутизацией.

Можно представить его как диспетчера:

Запрос
  ↓
urls.py
  ↓
Куда отправить запрос?
2. 🗺️ Что такое URL-маршрутизация?

Представь сайт:

127.0.0.1:8000/
127.0.0.1:8000/about/
127.0.0.1:8000/blog/
127.0.0.1:8000/contact/

У каждого URL может быть своё поведение.

Например:

/        → главная
/about/  → информация о сайте
/blog/   → список постов
/contact/ → контакты

Django должен сопоставить URL с определённым кодом.

Например:

"/about/"
    ↓
about_view()
3. 👀 Что такое View?

View — это код, который обрабатывает запрос и возвращает ответ.

Например:

from django.http import HttpResponse


def hello(request):
    return HttpResponse("Hello Django!")

Здесь:

def hello(request):

это View.

А:

return HttpResponse("Hello Django!")

означает:

«Верни браузеру HTTP-ответ с текстом Hello Django!».

4. 🧠 Очень важное разделение

У нас появляются две разные задачи.

urls.py

Отвечает:

Куда направить запрос?

views.py

Отвечает:

Что сделать с запросом?

Например:

Браузер
   │
   │ GET /hello/
   ↓
urls.py
   │
   │ "hello/" → hello
   ↓
views.py
   │
   │ hello(request)
   ↓
HttpResponse("Hello Django!")
   │
   ↓
Браузер

Это одна из самых важных схем сегодняшнего дня.

5. Создаём первое View

Открой:

blog/views.py

Сейчас там примерно:

from django.shortcuts import render

Добавь:

from django.http import HttpResponse


def hello(request):
    return HttpResponse("Hello Django!")

Теперь у нас есть функция:

hello

Она принимает:

request

и возвращает:

HttpResponse
6. Что такое request?

Ты увидишь такую конструкцию постоянно:

def hello(request):

request — это объект, содержащий информацию о запросе пользователя.

Например, Django может узнать из него:

какой HTTP-метод использовался;
какие параметры передали;
какие заголовки отправил браузер;
кто пользователь;
какую информацию содержит запрос.

Пока нам достаточно упрощённой модели:

request
   ↓
«Что пользователь попросил у Django?»
7. Что такое HttpResponse?

Мы написали:

return HttpResponse("Hello Django!")

HttpResponse — это HTTP-ответ.

То есть:

request
    ↓
View
    ↓
response

Например:

Запрос:
GET /hello/

Ответ:
Hello Django!

Браузер получает ответ и показывает его пользователю.

8. 🛣️ Теперь нужно связать URL с View

Создать View недостаточно.

У нас сейчас есть:

def hello(request):
    return HttpResponse("Hello Django!")

Но Django пока не знает:

«Когда пользователь откроет /hello/, нужно вызвать hello».

Для этого открываем:

mysite/urls.py

Сейчас там примерно:

from django.contrib import admin
from django.urls import path


urlpatterns = [
    path("admin/", admin.site.urls),
]
9. Импортируем наше View

Добавляем:

from blog.views import hello

Получается:

from django.contrib import admin
from django.urls import path

from blog.views import hello


urlpatterns = [
    path("admin/", admin.site.urls),
]

Теперь Django знает о функции:

hello
10. Добавляем маршрут

В urlpatterns добавляем:

path("hello/", hello),

Получается:

from django.contrib import admin
from django.urls import path

from blog.views import hello


urlpatterns = [
    path("admin/", admin.site.urls),
    path("hello/", hello),
]

Теперь Django знает:

/hello/
   ↓
hello()
11. 🚀 Проверяем

Запускаем:

py manage.py runserver

Открываем:

http://127.0.0.1:8000/hello/

Должно появиться:

Hello Django!

🎉

Поздравляю.

Ты только что создал свою первую страницу Django.

12. 🧠 Разбираем path()

Мы написали:

path("hello/", hello)

У path() здесь два основных аргумента:

path(URL, VIEW)

То есть:

path("hello/", hello)

означает:

Если URL соответствует hello/, вызвать hello.

13. Почему мы пишем hello, а не hello()?

Это очень важный момент.

Правильно:

path("hello/", hello)

Неправильно:

path("hello/", hello())

Почему?

Потому что:

hello

— это ссылка на функцию.

А:

hello()

— это немедленный вызов функции.

Django нужно сказать:

«Вот функция, вызови её, когда придёт подходящий запрос».

Поэтому:

hello

а не:

hello()
14. 🔥 Сделаем ещё одну страницу

В blog/views.py:

from django.http import HttpResponse


def hello(request):
    return HttpResponse("Hello Django!")


def about(request):
    return HttpResponse("This is the About page.")

Теперь в mysite/urls.py:

from django.contrib import admin
from django.urls import path

from blog.views import hello, about


urlpatterns = [
    path("admin/", admin.site.urls),
    path("hello/", hello),
    path("about/", about),
]

Теперь у нас:

/hello/
    ↓
Hello Django!

/about/
    ↓
This is the About page.
15. 🧠 Посмотри на архитектуру

Сейчас у тебя получилось:

mysite/
│
├── manage.py
│
├── mysite/
│   ├── settings.py
│   └── urls.py
│
└── blog/
    └── views.py

Связь:

mysite/urls.py
       │
       ├── /hello/ → blog.views.hello
       │
       └── /about/ → blog.views.about
16. А если URL не существует?

Допустим, ты открываешь:

http://127.0.0.1:8000/banana/

А такого маршрута нет:

path("banana/", ...)

Django не найдёт подходящий маршрут.

В режиме разработки ты увидишь:

404

Это означает:

404 Not Found

То есть:

Django не нашёл подходящий URL.

17. 🧠 Как Django ищет маршрут?

Посмотри:

urlpatterns = [
    path("admin/", admin.site.urls),
    path("hello/", hello),
    path("about/", about),
]

Django проверяет маршруты.

Условно:

Запрос /hello/

↓
admin/ ? ❌
↓
hello/ ? ✅
↓
вызываем hello()

А если:

Запрос /banana/

↓
admin/ ? ❌
↓
hello/ ? ❌
↓
about/ ? ❌
↓
404
18. ⚠️ Важная деталь: порядок маршрутов

Порядок urlpatterns имеет значение.

Django проверяет маршруты сверху вниз и использует первый подходящий маршрут.

Поэтому порядок маршрутов иногда критически важен.

Мы подробнее увидим это, когда начнём работать с динамическими URL.

19. 🏗️ Почему не хранить все URL в главном urls.py?

Сейчас у нас маленький проект:

/hello/
/about/

И всё удобно.

Но представь большой проект:

/users/
/users/login/
/users/register/
/users/profile/
/blog/
/blog/posts/
/blog/posts/1/
/blog/categories/
/comments/
/comments/create/
/shop/
/shop/products/
/shop/cart/

Если записать всё в:

mysite/urls.py

файл быстро станет огромным.

Поэтому Django позволяет каждому App иметь свой urls.py.

И это очень важный следующий шаг.

20. 🧩 Создаём blog/urls.py

Django автоматически его не создаёт.

Создай файл:

blog/
├── admin.py
├── apps.py
├── models.py
├── tests.py
├── views.py
└── urls.py       ← создаём сами

Внутри:

from django.urls import path
from . import views


urlpatterns = [
    path("hello/", views.hello),
    path("about/", views.about),
]

Обрати внимание:

from . import views

Точка:

.

означает:

текущий пакет blog.

21. 🔗 Подключаем blog/urls.py

Теперь главный:

mysite/urls.py

Можно сделать так:

from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("blog.urls")),
]

Здесь появился:

include
22. Что делает include()?

Он говорит Django:

«Если запрос подходит сюда, передай дальнейшую маршрутизацию другому urls.py.»

Получается:

Главный urls.py
        │
        │ include("blog.urls")
        ↓
   blog/urls.py
        │
   ┌────┴────┐
   ↓         ↓
hello/     about/

Это позволяет каждому App управлять своими маршрутами.

23. 🧠 Теперь структура становится красивее
mysite/
│
├── manage.py
│
├── mysite/
│   ├── settings.py
│   └── urls.py
│
└── blog/
    ├── urls.py
    └── views.py

Главный urls.py:

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("blog.urls")),
]

App blog:

urlpatterns = [
    path("hello/", views.hello),
    path("about/", views.about),
]
24. 🧠 Что происходит теперь?

Пользователь открывает:

/hello/

Django делает:

                    /hello/
                       ↓
                mysite/urls.py
                       ↓
              include("blog.urls")
                       ↓
                 blog/urls.py
                       ↓
                   hello/
                       ↓
                views.hello
                       ↓
             HttpResponse(...)
                       ↓
                   Браузер

Вот это одна из главных схем Django.

25. А почему path("", include(...))?

Мы написали:

path("", include("blog.urls"))

Пустая строка означает:

«Ничего не добавляй к URL на этом уровне».

Поэтому:

/hello/

переходит в:

blog/urls.py

где уже находится:

path("hello/", views.hello)

И получается:

"" + "hello/"
       ↓
   /hello/
26. Можно использовать префикс

Например:

path("blog/", include("blog.urls"))

Тогда:

/hello/

уже не будет адресом нашего View.

Нужно будет:

/blog/hello/

Потому что:

blog/ + hello/
       ↓
   blog/hello/

Это очень удобно для организации больших проектов.

🧠 Теперь проверяем понимание

Не спеши. Здесь я хочу увидеть именно твои рассуждения.

Задание 1

Объясни своими словами:

Что такое View?

Не используй официальное определение. Представь, что объясняешь другу.

Задание 2

В чём разница между:

urls.py

и:

views.py

Что делает каждый?

Задание 3

Что означает:

path("hello/", views.hello)

Разбери эту строку по частям.

Задание 4

Почему здесь:

path("hello/", views.hello)

мы пишем:

views.hello

а не:

views.hello()
Задание 5

Что произойдёт, если пользователь откроет:

http://127.0.0.1:8000/banana/

а такого маршрута нет?

⌨️ Практика — теперь код пишешь ты
Задача 6 — первое View

В:

blog/views.py

создай:

def hello(request):
    return HttpResponse("Hello Django!")

Не забудь импорт:

from django.http import HttpResponse
Задача 7 — подключаем URL

Создай:

blog/urls.py

и подключи:

from django.urls import path
from . import views


urlpatterns = [
    path("hello/", views.hello),
]

Затем подключи blog.urls в главном:

mysite/urls.py

через:

include
Задача 8 — проверка

Запусти:

py manage.py runserver

Открой:

http://127.0.0.1:8000/hello/

Ты должен увидеть:

Hello Django!
⭐ Мини-челлендж

Добавь вторую View:

about

Она должна возвращать:

This is my blog.

И сделай URL:

/about/

В итоге:

/hello/
    ↓
Hello Django!

/about/
    ↓
This is my blog.
🔥 Финальный челлендж

Не заглядывая выше, объясни весь путь запроса:

http://127.0.0.1:8000/about/

начиная с момента, когда пользователь нажал Enter в браузере, и заканчивая моментом, когда браузер получил:

This is my blog.

Постарайся рассказать примерно как цепочку:

Браузер
   ↓
?
   ↓
?
   ↓
?
   ↓
HttpResponse
   ↓
Браузер
🥋 Главная мысль Дня 3

Если сегодня запомнить только одну вещь, пусть это будет:

URL
 ↓
urls.py
 ↓
View
 ↓
Response

И ещё одно правило:

urls.py решает, КУДА направить запрос.
views.py решает, ЧТО сделать с запросом.

Сегодня твоя задача — не просто скопировать код, а самостоятельно построить эту цепочку. Именно здесь Django начинает становиться понятным. 🥋

🥋 День 4 — Templates (шаблоны Django)
Этап 1 · Основы Django · Продолжительность: примерно 45–60 минут

Цели тренировки:
- Понять, зачем Django нужны шаблоны.
- Создать HTML-файлы в правильной структуре папок.
- Научиться использовать render().
- Передавать данные из views.py в HTML.
- Создать две настоящие страницы для своего блога.

1. Почему одного HttpResponse недостаточно?
В прошлый раз ты писал представление примерно так:
from django.http import HttpResponsedef hello(request):    return HttpResponse("Hello Django!")



Это работает. Но представь, что ты создаёшь полноценный блог. На странице должны быть заголовок, меню, статьи, изображения, кнопки и оформление.
Можно написать HTML прямо внутри Python:
def home(request):    return HttpResponse("""        <html>            <body>                <h1>Мой блог</h1>                <p>Добро пожаловать!</p>            </body>        </html>    """)



Но чем больше страница, тем неудобнее поддерживать такой код. HTML смешивается с Python.
Поэтому Django предлагает Templates — шаблоны.
Шаблон — это обычно отдельный HTML-файл, который Django использует для формирования страницы.
Например:
blog/
├── views.py
└── templates/
    └── blog/
        └── home.html


В views.py хранится логика, а в home.html — разметка страницы.
🧠 Главное различие:
- views.py — решает, что нужно сделать с запросом.
- home.html — описывает, как должна выглядеть страница.
- Django связывает их и отправляет результат браузеру.
2. Создаём первый шаблон
Открой свой проект D:\django-studying\mysite.
Внутри приложения blog создай папки и файл:
mysite/
├── manage.py
├── mysite/
└── blog/
    ├── views.py
    ├── urls.py
    └── templates/
        └── blog/
            └── home.html


Обрати внимание: здесь две папки с названием blog на разных уровнях. Это нормально.
- Первая blog — приложение Django.
- Вторая blog внутри templates — пространство имён шаблонов, помогающее не путать файлы разных приложений.
Открой home.html и напиши:

<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Мой блог</title>
</head>
<body>
    <h1>Добро пожаловать в мой блог!</h1>
    <p>Это моя первая страница Django.</p>
</body>
</html>



Это обычный HTML. Пока здесь нет никаких специальных конструкций Django.
3. Что такое render()?
Теперь нужно научить Django находить HTML-файл и возвращать его пользователю.
Для этого используется функция render().
Открой blog/views.py:
from django.shortcuts import renderdef home(request):    return render(request, "blog/home.html")



Разберём по частям:
Код	Значение
render	Находит шаблон и формирует ответ
request	Текущий HTTP-запрос
"blog/home.html"	Путь к шаблону относительно каталога templates
Обрати внимание: мы больше не импортируем HttpResponse, потому что для этой страницы используем render().
Что происходит внутри?
Браузер
Запрашивает /

mysite/urls.py → blog/urls.py
Django находит нужный маршрут

views.home()
Представление вызывает render()

templates/blog/home.html
Django обрабатывает шаблон и формирует HTML-ответ

Браузер
Отображает готовую страницу


Важный нюанс: браузер обычно получает уже сформированный HTML, а не сам шаблонный файл с сервера.
4. Подключаем страницу к URL
Чтобы открыть страницу, Django должен знать, какой адрес вызывает представление home.
В blog/urls.py добавь маршрут:
from django.urls import pathfrom . import viewsurlpatterns = [    path("", views.home, name="home"),]



Здесь "" означает пустой путь внутри этого набора маршрутов.
А в mysite/urls.py у тебя уже должно быть подключение приложения:
from django.contrib import adminfrom django.urls import include, pathurlpatterns = [    path("admin/", admin.site.urls),    path("", include("blog.urls")),]



Поэтому адрес / попадёт в blog.urls.py, а затем вызовет views.home.
Если у тебя уже есть маршруты hello/ и about/, не удаляй их — просто добавь новый маршрут в список.
Теперь запусти сервер из папки, где находится manage.py:
py manage.py runserver


Открой в браузере:
http://127.0.0.1:8000/
Если всё настроено правильно, увидишь заголовок «Добро пожаловать в мой блог!».
Если возникнет ошибка TemplateDoesNotExist, первым делом проверь путь:
blog/templates/blog/home.html


Именно структура папок и строка "blog/home.html" должны соответствовать друг другу.
5. Передаём данные из Python в шаблон
А теперь начинается самое интересное, ученик!
Представь, что заголовок страницы должен меняться. Не хочется создавать отдельный HTML-файл для каждого заголовка.
Можно передать данные из представления в шаблон через контекст.
Измени blog/views.py:
from django.shortcuts import renderdef home(request):    context = {        "title": "Мой первый блог",        "message": "Рад видеть тебя на моей странице!",    }    return render(request, "blog/home.html", context)



Что здесь происходит?
context — обычный Python-словарь. Его ключи позволяют обращаться к переданным значениям из шаблона.
Теперь измени home.html:
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>{{ title }}</title>
</head>
<body>
    <h1>{{ title }}</h1>
    <p>{{ message }}</p>
</body>
</html>


Обрати внимание на конструкцию {{ title }}. Это синтаксис Django Template Language (DTL), который мы подробно разберём на следующем уроке.
Пока запомни простое правило:
- В Python ты передаёшь словарь context.
- В HTML обращаешься к значениям через {{ имя_переменной }}.
В браузере вместо {{ title }} отобразится «Мой первый блог», а вместо {{ message }} — «Рад видеть тебя на моей странице!».
🧠 Не путай два уровня:
"title": "Мой первый блог"



Это Python-код.
<h1>{{ title }}</h1>


Это шаблон HTML с переменной Django.
6. Создаём вторую страницу — about.html
Теперь добавим страницу «О блоге».
Создай файл:
blog/templates/blog/about.html


Содержимое:
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>О блоге</title>
</head>
<body>
    <h1>О моём блоге</h1>
    <p>Здесь я изучаю Django и создаю свой первый сайт.</p>
</body>
</html>


Добавь представление в blog/views.py:
def about(request):    return render(request, "blog/about.html")



Не удаляй home. Теперь в файле должны находиться оба представления.
Добавь маршрут в blog/urls.py:
path("about/", views.about, name="about"),



В результате список маршрутов будет выглядеть примерно так:
urlpatterns = [    path("", views.home, name="home"),    path("about/", views.about, name="about"),]



Теперь у твоего блога две страницы:
- http://127.0.0.1:8000/
- http://127.0.0.1:8000/about/
Поздравляю: ты уже разделяешь логику и HTML так, как это обычно делают в Django-проектах!

7. Нужно ли менять settings.py?
Обычно для нашего случая — нет.
В стандартных настройках Django параметр APP_DIRS внутри TEMPLATES включён:
"APP_DIRS": True,



Это позволяет Django искать шаблоны в папках templates зарегистрированных приложений.
Поскольку blog уже добавлен в INSTALLED_APPS, Django сможет искать шаблоны приложения blog.
Если вдруг шаблон не находится, проверь три вещи:
1. Приложение blog зарегистрировано в INSTALLED_APPS.
2. Файл находится в blog/templates/blog/.
3. В render() указан путь "blog/home.html", а не путь к файлу на диске вроде D:\django-studying\mysite\....
Не нужно менять настройки просто ради изменения. Сначала используй стандартную конфигурацию.

🧠 Главное за день

Template
HTML-файл, из которого Django формирует страницу.




render(request, "blog/home.html")
Загружает шаблон и возвращает HTTP-ответ с результатом его обработки.




Context
Словарь с данными, которые представление передаёт шаблону.




URL → View → Template → HTML-ответ
Общая цепочка обработки запроса в нашем примере.



8. Теперь проверяем понимание
Сначала ответь на вопросы самостоятельно, а потом сверяйся с кодом на практике.
Вопрос 1. Почему удобнее хранить HTML в шаблонах, а не писать всю разметку внутри HttpResponse()?
Вопрос 2. Что делает этот код?
return render(request, "blog/about.html")



Вопрос 3. Где Django будет искать шаблон, если в представлении указано "blog/home.html"?
- A. В корне проекта рядом с manage.py.
- B. В blog/templates/blog/home.html.
- C. В blog/views.py.
Вопрос 4. Что попадёт в браузер, если представление содержит:
context = {"username": "Alex"}return render(request, "blog/home.html", context)



а шаблон содержит:
<h1>Привет, {{ username }}!</h1>


Вопрос 5. Чем отличаются urls.py, views.py и home.html?

⌨️ 9. Практика — теперь код пишешь ты
Ученик, здесь начинается самостоятельная работа. Выполни задания в своём проекте mysite.
Задание 1 — Главная страница
Создай home.html и выведи на страницу:
- Заголовок «Мой блог».
- Абзац «Я изучаю Django».
- Заголовок вкладки браузера «Главная».
Легко

Задание 2 — Страница «О нас»
Создай about.html, представление about() и маршрут about/.
Страница должна открываться по адресу /about/ и содержать описание твоего блога.
Легко

Задание 3 — Передача данных
В представлении home() создай словарь:
context = {    "title": "Блог ученика",    "author": "Django Student",}



Передай его в render() и отобрази оба значения в home.html через {{ title }} и {{ author }}.
Средне

Задание 4 — Две страницы, один проект
Проверь, что главная страница и /about/ работают независимо друг от друга. Убедись, что каждая использует свой HTML-шаблон.
Средне


⭐ Мини-испытание
На главной странице добавь ссылки для перехода между двумя страницами:
<a href="/">Главная</a>
<a href="/about/">О блоге</a>


Проверь, что обе ссылки работают.
Пока используем обычные адреса. Позже научимся строить ссылки с помощью именованных маршрутов Django.
🔥 Финальный вызов сенсея
Объясни своими словами, что произойдёт после того, как пользователь откроет http://127.0.0.1:8000/about/.
В ответе обязательно упомяни:
1. Как Django находит маршрут.
2. Какое представление вызывается.
3. Что делает render().
4. Откуда берётся HTML.
5. Что в итоге получает браузер.

Когда закончишь, ученик, пришли мне ответы на пять вопросов и код файлов views.py, urls.py и home.html. Если всё заработает, можешь сразу добавить about.html.
Сенсей проверит твой код, укажет на ошибки, оценит понимание и выставит оценку за День 4. 🥋

🥋 День 5 — Django Template Language (DTL)
Этап 1 · Основы Django · Примерно 45–60 минут

Цели сегодняшней тренировки:
- Научиться выводить переменные в HTML.
- Освоить фильтры шаблонов.
- Использовать условия {% if %}.
- Использовать циклы {% for %}.
- Создать страницу блога со списком статей.

1. Что такое Django Template Language?
Django Template Language, или DTL, — это язык шаблонов, который позволяет вставлять данные и простую логику в HTML.
Например, у тебя есть представление:
from django.shortcuts import renderdef home(request):    context = {        "title": "Мой блог",        "author": "Алексей",    }    return render(request, "blog/home.html", context)



В шаблоне можно написать:
<h1>{{ title }}</h1>
<p>Автор: {{ author }}</p>


В браузере пользователь увидит:
Мой блог
Автор: Алексей


Django подставит значения из словаря context вместо выражений в двойных фигурных скобках.
Два вида конструкций, которые нужно различать
Конструкция	Назначение	Пример
{{ ... }}	Вывести значение	{{ title }}
{% ... %}	Выполнить управляющую конструкцию	{% if user %}
Запомни простое правило:
- Двойные фигурные скобки — показываем данные.
- Фигурные скобки с процентами — управляем выводом.

2. Переменные в шаблонах
Переменные могут содержать строки, числа, списки, словари и другие данные, которые передаются в шаблон.
Например, в views.py:
def home(request):    context = {        "title": "Мой блог",        "author": "Алексей",        "year": 2026,        "is_published": True,    }    return render(request, "blog/home.html", context)



В home.html:
<h1>{{ title }}</h1>
<p>Автор: {{ author }}</p>
<p>Год: {{ year }}</p>
<p>Опубликовано: {{ is_published }}</p>


Django выведет значения этих переменных. Для True результатом будет текст True.
Что, если переменной нет?
Например, в шаблоне написано:
<p>{{ username }}</p>


Но ключа username в контексте нет.
По умолчанию Django обычно выведет пустую строку вместо значения отсутствующей переменной.
Это удобно, но иногда может скрыть ошибку, поэтому важно проверять, какие данные передаются в шаблон.

3. Фильтры — изменяем отображение данных
Фильтры позволяют преобразовать значение прямо в шаблоне. Они записываются через вертикальную черту |.
Полезные фильтры
lower — строчные буквы
{{ title|lower }}


Если title = "MY BLOG", получится my blog.


upper — заглавные буквы
{{ title|upper }}


My Blog → MY BLOG.


title — заглавные буквы в начале слов
{{ title|title }}


my first blog → My First Blog.


length — длина строки или количество элементов
{{ title|length }}


Для строки Django результат будет 6.


default — значение по умолчанию
{{ username|default:"Гость" }}


Если username отсутствует или имеет пустое значение, Django выведет Гость.


Можно использовать несколько фильтров подряд:
{{ title|lower|title }}


Сначала Django преобразует строку в строчные буквы, а затем применит фильтр title.
🧠 Важно: фильтр изменяет то, как значение отображается в шаблоне. Он не переписывает исходную переменную в Python.

4. Условия {% if %}
Представь, что опубликованные статьи должны отображаться, а неопубликованные — нет.
Для этого есть условные конструкции.
{% if is_published %}
    <p>Статья опубликована</p>
{% else %}
    <p>Статья пока скрыта</p>
{% endif %}


Если в контексте:
"is_published": True



пользователь увидит «Статья опубликована».
Если значение False, сработает ветка else.
elif — несколько вариантов
{% if status == "published" %}
    <p>Опубликовано</p>
{% elif status == "draft" %}
    <p>Черновик</p>
{% else %}
    <p>Неизвестный статус</p>
{% endif %}


Здесь Django проверяет условия сверху вниз и выполняет подходящую ветку.
В шаблонах можно использовать сравнения, например:
- == — равно;
- != — не равно;
- > — больше;
- < — меньше;
- and — и;
- or — или;
- not — отрицание.
Пример:
{% if age >= 18 and has_access %}
    <p>Доступ разрешён</p>
{% endif %}


Ветку else можно опустить, если альтернативный вывод не нужен.
Не забывай {% endif %}. Он закрывает блок условия.

5. Циклы {% for %}
Теперь самое полезное для блога.
Допустим, у нас есть список статей:
def home(request):    context = {        "posts": [            "Первый пост",            "Мой путь в Django",            "Изучаем шаблоны",        ]    }    return render(request, "blog/home.html", context)



Как вывести все статьи? Не нужно писать три отдельных заголовка. Используй цикл:
<h1>Мои статьи</h1>

{% for post in posts %}
    <h2>{{ post }}</h2>
{% endfor %}


Django переберёт список и выведет каждый элемент.
Результат:
Мои статьи

Первый пост
Мой путь в Django
Изучаем шаблоны


Разберём конструкцию:
- posts — список, переданный из Python.
- post — переменная, которая на каждой итерации получает очередной элемент.
- {% endfor %} — закрывает цикл.
Название post выбираешь ты. Можно назвать переменную article, item или иначе.
Цикл с условием
Можно проверять, есть ли статьи:
{% for post in posts %}
    <h2>{{ post }}</h2>
{% empty %}
    <p>Пока статей нет.</p>
{% endfor %}


Блок empty выполнится, если список пуст или коллекция не содержит элементов.
Это удобнее, чем отдельно проверять длину списка.
Переменная forloop
Внутри цикла Django предоставляет специальный объект forloop.
Например:
{% for post in posts %}
    <p>{{ forloop.counter }}. {{ post }}</p>
{% endfor %}


forloop.counter начинает нумерацию с 1.
А forloop.counter0 начинает с 0.
Если список содержит три статьи, результат будет выглядеть так:
1. Первый пост
2. Мой путь в Django
3. Изучаем шаблоны



6. Циклы и словари — почти настоящий блог
Обычно статья содержит не только заголовок. У неё может быть автор и текст.
Передадим список словарей:
def home(request):    context = {        "posts": [            {                "title": "Первая статья",                "author": "Анна",                "published": True,            },            {                "title": "Изучаем Django",                "author": "Иван",                "published": False,            },        ]    }    return render(request, "blog/home.html", context)



В шаблоне:
<h1>Мой блог</h1>

{% for post in posts %}
    <article>
        <h2>{{ post.title }}</h2>
        <p>Автор: {{ post.author }}</p>

        {% if post.published %}
            <p>Статья опубликована</p>
        {% else %}
            <p>Черновик</p>
        {% endif %}
    </article>
{% empty %}
    <p>Статей пока нет.</p>
{% endfor %}


Обрати внимание на post.title и post.author.
В Django Template Language точечная запись позволяет обращаться к значениям словаря по ключу. Поэтому post.title соответствует значению ключа "title".
Здесь мы объединили три навыка:
1. Цикл перебирает статьи.
2. Переменные выводят заголовок и автора.
3. Условие определяет, опубликована ли статья.
Это уже основа страницы списка статей в Django.

7. Практика — теперь код пишешь ты
Переходим от теории к тренировке. Все задания выполняй в своём проекте mysite.
Задание 1 — фильтры
Передай в контекст переменную:
"title": "my first django blog"



В home.html выведи её с помощью фильтра title, чтобы получилось My First Django Blog.
Легко

Задание 2 — условие
Передай в контекст:
"is_published": False



Используя {% if %} и {% else %}, выведи сообщение о том, что статья пока не опубликована.
Затем поменяй значение на True и проверь, что сообщение изменилось.
Легко

Задание 3 — список статей
Передай список из трёх заголовков:
"posts": [    "Мой первый пост",    "Учусь работать с Django",    "Мои планы на проект",]



Выведи все заголовки через цикл {% for %}. Не пиши каждый заголовок вручную в HTML.
Средне

Задание 4 — пустой список
Добавь {% empty %} в цикл.
Проверь два варианта:
- Список содержит три статьи.
- Список пуст: "posts": [].
Во втором случае должна появляться надпись «Статей пока нет».
Средне

Задание 5 — карточки статей
Создай список из двух словарей. У каждой статьи должны быть:
- title — заголовок;
- author — автор;
- published — True или False.
Через цикл выведи заголовок и автора, а через условие покажи статус публикации.
Продвинутый уровень


⭐ Мини-испытание
Добавь перед списком статей заголовок с количеством статей:
<p>Количество статей: {{ posts|length }}</p>


Проверь, что количество соответствует длине списка. Что произойдёт, если список станет пустым?
🔥 Финальный вызов сенсея
Ответь своими словами на вопросы:
1. Чем отличаются {{ variable }} и {% if %}?
2. Для чего нужны фильтры и что делает {{ title|upper }}?
3. Чем отличаются {% empty %} и {% else %}?
4. Что делает forloop.counter?
5. Почему список статей лучше передавать из views.py, а не прописывать каждую статью вручную в HTML?

🧠 Контрольная карта дня
Что уже освоено?
0 из 6

[ ] Выводить переменные через {{ ... }}
[ ] Использовать фильтры
[ ] Писать условия if / elif / else
[ ] Перебирать списки через for
[ ] Обрабатывать пустой список через empty
[ ] Выводить данные из словарей

Ученик, сегодня ты познакомился с инструментами, которые превращают простой HTML в динамическую страницу. Следующий шаг после закрепления этой темы — День 6: наследование шаблонов, где мы создадим общий макет сайта, чтобы не дублировать меню, шапку и подвал на каждой странице.
Когда закончишь практику, пришли ответы на пять вопросов и код views.py и home.html. Сенсей проверит работу и выставит оценку. 🥋

🥋 День 6 — Наследование шаблонов Django
Этап 1 · Основы Django · Примерно 45–60 минут

Цели тренировки:
- Понять, зачем нужно наследование шаблонов.
- Создать общий шаблон base.html.
- Освоить {% extends %} и {% block %}.
- Научиться подключать повторяющиеся фрагменты через {% include %}.
- Переработать свой блог так, чтобы главная страница и страница «О блоге» использовали общий макет.

1. Проблема дублирования HTML
Допустим, сейчас у тебя есть два файла.

home.html:
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Главная</title>
</head>
<body>
    <h1>Мой блог</h1>
    <p>Список статей...</p>
</body>
</html>


about.html:
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>О блоге</title>
</head>
<body>
    <h1>Мой блог</h1>
    <p>Информация о блоге...</p>
</body>
</html>


Видишь повторения? Обе страницы содержат DOCTYPE, html, head, body и одинаковый главный заголовок.

Если захочешь добавить навигацию, придётся копировать её в оба файла. Если страниц станет двадцать — работы станет ещё больше.

Решение — наследование шаблонов.

Мы создадим один общий шаблон с повторяющейся разметкой, а дочерние шаблоны будут добавлять только уникальное содержимое.
2. Создаём base.html
Внутри приложения blog создай новый файл:
blog/
└── templates/
    └── blog/
        ├── base.html
        ├── home.html
        └── about.html


В base.html разместим общий каркас сайта:

<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Мой блог{% endblock %}</title>
</head>
<body>
    <header>
        <h1>Мой блог</h1>

        <nav>
            <a href="/">Главная</a>
            <a href="/about/">О блоге</a>
        </nav>
    </header>

    <main>
        {% block content %}
        {% endblock %}
    </main>

    <footer>
        <p>Мой учебный проект на Django</p>
    </footer>
</body>
</html>



Обрати внимание на две новые конструкции:
{% block title %}Мой блог{% endblock %}


и
{% block content %}
{% endblock %}


Они обозначают участки, содержимое которых дочерний шаблон может переопределить.
- title — блок для заголовка вкладки браузера.
- content — блок для основного содержимого страницы.
Названия блоков ты выбираешь сам, но они должны совпадать в родительском и дочернем шаблонах.

🧠 Представь base.html как каркас дома: стены и фундамент уже есть, а каждая дочерняя страница оформляет свою комнату.
3. {% extends %} — наследуем общий шаблон
Теперь открой home.html. Удали из него полный HTML-каркас и замени содержимое следующим:

{% extends "blog/base.html" %}

{% block title %}Главная — Мой блог{% endblock %}

{% block content %}
    <h2>{{ title|title }}</h2>
    <p>{{ message }}</p>

    <h3>Мои статьи</h3>

    {% for post in posts %}
        <article>
            <h4>{{ post }}</h4>
        </article>
    {% empty %}
        <p>Пока статей нет.</p>
    {% endfor %}
{% endblock %}



Самая важная строка:
{% extends "blog/base.html" %}


Она сообщает Django, что этот шаблон наследует разметку base.html.

Затем дочерний шаблон переопределяет блоки title и content.

Важно: {% extends %} обычно ставят первой шаблонной конструкцией в файле, до основного содержимого.
Что увидит пользователь?
Django объединит общий каркас из base.html с содержимым блоков из home.html.

В результате страница получит:
- общий заголовок сайта;
- навигацию;
- заголовок вкладки «Главная — Мой блог»;
- текст и список статей;
- общий подвал.
Тебе не пришлось повторять весь HTML-каркас!
4. Наследуем шаблон на странице about.html
Теперь сделаем то же самое для страницы «О блоге».

Замени содержимое about.html:

{% extends "blog/base.html" %}

{% block title %}О блоге — Мой блог{% endblock %}

{% block content %}
    <h2>О моём блоге</h2>
    <p>Здесь я изучаю Django и создаю свой первый сайт.</p>
{% endblock %}



Обрати внимание: здесь нет собственного html, head, body, меню или подвала. Всё это приходит из родительского шаблона.

Теперь обе страницы используют общий дизайн.

Если ты изменишь меню в base.html, изменения появятся на обеих страницах автоматически.
Как работает наследование
base.html

Общий HTML, навигация, блоки, подвал


home.html

Переопределяет title и content


about.html

Переопределяет title и content




5. Что будет, если блок не переопределить?
В родительском шаблоне можно указать содержимое блока по умолчанию:
{% block sidebar %}
    <p>Добро пожаловать в мой блог!</p>
{% endblock %}


Если дочерний шаблон не определит собственный блок sidebar, Django оставит содержимое родительского блока.

Если же дочерний шаблон переопределит его, будет использовано содержимое дочернего шаблона — если только ты явно не включишь родительское содержимое через {{ block.super }}.

Например:
{% block sidebar %}
    {{ block.super }}
    <p>Дополнительная информация</p>
{% endblock %}


Здесь {{ block.super }} вставляет содержимое этого блока из родительского шаблона.

Пока достаточно запомнить: блок можно переопределить, оставить родительским или дополнить родительским содержимым.
6. {% include %} — подключаем отдельные фрагменты
Наследование — не единственный инструмент повторного использования HTML.

Представь, что у тебя есть отдельная карточка, которую нужно показывать на нескольких страницах. Для этого подходит {% include %}.

Создай файл:
blog/templates/blog/includes/navigation.html


Внутри:
<nav>
    <a href="/">Главная</a>
    <a href="/about/">О блоге</a>
</nav>


Теперь в base.html замени старый блок <nav>...</nav> на:
{% include "blog/includes/navigation.html" %}


Django вставит содержимое указанного шаблона в это место.

Зачем это нужно? Навигация хранится отдельно, поэтому её проще переиспользовать и поддерживать.
{% extends %} или {% include %}?
Конструкция	Для чего
{% extends %}	Строит страницу на основе общего родительского шаблона
{% block %}	Определяет участок, который дочерний шаблон может заменить
{% include %}	Вставляет другой шаблон в конкретное место

Простое правило:
- extends — наследуем каркас.
- block — определяем изменяемые участки.
- include — вставляем повторно используемый фрагмент.
Это три разных инструмента, и они отлично дополняют друг друга.
7. Передача данных в {% include %}
Включаемому шаблону тоже можно передать данные.

Допустим, создаём файл blog/templates/blog/includes/greeting.html:
<p>Добро пожаловать, {{ username }}!</p>


В основном шаблоне:
{% include "blog/includes/greeting.html" with username="Алексей" %}


Вставленный фрагмент выведет приветствие с указанным именем.

По умолчанию включаемый шаблон также получает доступ к текущему контексту. При необходимости можно использовать only, чтобы ограничить его контекст переданными значениями:
{% include "blog/includes/greeting.html" with username="Алексей" only %}


Пока не обязательно применять only везде. Просто знай, что такая возможность существует.

8. Практика — теперь код пишешь ты
Ученик, пора закрепить материал на своём проекте mysite.
Задание 1 — общий каркас
Создай base.html, добавь в него общий HTML-каркас, название блога, навигацию и подвал.

В нём должны быть блоки title и content.
Легко

Задание 2 — главная страница
Перепиши home.html, чтобы он наследовал base.html.

Выведи заголовок, сообщение и список статей. Сохрани работу {{ title }}, {{ message }} и цикла {% for %}.
Средне

Задание 3 — страница «О блоге»
Перепиши about.html, чтобы он тоже наследовал base.html.

Укажи отдельный заголовок вкладки и описание страницы. Проверь, что навигация и подвал одинаковые на обеих страницах.
Средне

Задание 4 — отдельная навигация
Вынеси меню в blog/templates/blog/includes/navigation.html и подключи его в base.html через {% include %}.

Проверь, что ссылки по-прежнему работают.
Продвинутый уровень


⭐ Мини-испытание
Добавь в base.html новый блок sidebar с текстом по умолчанию.

Затем переопредели его в home.html, чтобы на главной странице показывался список полезных тем, которые ты изучаешь: Python, Django и HTML.

На странице about.html оставь содержимое блока по умолчанию.
🔥 Финальный вызов сенсея
Ответь своими словами:
1. Какую проблему решает наследование шаблонов?
2. Для чего нужны {% extends %} и {% block %}?
3. Чем {% include %} отличается от {% extends %}?
4. Что произойдёт, если дочерний шаблон не переопределит блок sidebar?
5. Почему лучше хранить меню в отдельном файле, если оно используется на нескольких страницах?

🧠 Контрольная карта дня
Готовность к следующему этапу

0 из 5

[ ] Создал base.html
[ ] Использовал extends и block
[ ] Переписал home.html и about.html
[ ] Подключил navigation.html через include
[ ] Проверил обе страницы в браузере

Ученик, если всё это освоишь, твои шаблоны станут гораздо чище и удобнее для расширения. На следующем этапе перейдём к моделям и базе данных — там статьи перестанут быть просто списком в views.py и смогут храниться по-настоящему.

Когда закончишь, пришли ответы на пять вопросов и код base.html, home.html, about.html и файла навигации. Сенсей проверит работу и выставит оценку за День 6. 🥋

🥋 День 7 — Что такое Model в Django
Начинаем новую главу
Сегодня изучим:
1. Что такое модель и зачем она нужна.
2. models.Model.
3. Поля моделей.
4. CharField, TextField, IntegerField.
5. BooleanField, DateTimeField.
6. Параметры default, null, blank.
Результат дня: создадим первую модель статьи для нашего блога.

1. Что такое Model?
До этого момента мы передавали данные в шаблоны прямо из views.py:
def home(request):    context = {        "title": "Моя первая статья",        "message": "Я изучаю Django!"    }    return render(request, "blog/home.html", context)



Но представь, что у нас не две статьи, а 1000.

Неужели мы будем вручную записывать все 1000 статей в views.py?

Конечно, нет!

Для этого существуют модели (Models).

Модель — это Python-класс, который описывает структуру данных, с которыми работает приложение. Django использует модель для взаимодействия с базой данных.

Например, у статьи блога могут быть:
- заголовок;
- текст;
- автор;
- количество просмотров;
- статус публикации;
- дата создания.
Вместо того чтобы вручную хранить эти данные в представлении, мы описываем их в модели.
2. Как модель связана с базой данных?
Представь следующую цепочку:
models.py

Описываем модель на Python

Migrations

Подготавливаем изменения структуры БД

Database

Появляется таблица для хранения данных


Сегодня сосредоточимся на первом пункте — создании моделей. Миграции подробно разберём в День 8.
3. Первый пример модели
Открой файл:
blog/models.py


Сейчас он, скорее всего, пустой.

Добавим первую модель:
from django.db import modelsclass Post(models.Model):    title = models.CharField(max_length=200)    text = models.TextField()



Разберём каждую строку.

Импорт:
from django.db import models



Подключаем инструменты Django для описания моделей и их полей.

Создание класса:
class Post(models.Model):



Здесь мы создаём класс Post.

Он наследуется от models.Model.

Что это означает?

Мы сообщаем Django, что Post — модель Django, а не просто обычный Python-класс.

Благодаря наследованию модель получает возможности для работы с базой данных через Django ORM.

Поля:
title = models.CharField(max_length=200)text = models.TextField()



Это описание данных, которые будут храниться у каждой статьи.

Например:
Поле	Значение
title	Изучаем Django
text	Сегодня я изучил модели Django

Обрати внимание: title и text — это не значения, а названия полей.
4. Основные типы полей Django
У каждого поля есть свой тип. Он определяет, какие данные можно хранить.
CharField — короткий текст
Используется для названий, заголовков, имён.
title = models.CharField(max_length=200)



max_length=200 означает, что максимальная длина значения — 200 символов.

Для CharField параметр max_length обязателен.
TextField — большой текст
Используется для длинных текстов: статьи, описания, комментарии.
text = models.TextField()



В отличие от CharField, здесь обычно не указывают max_length.
IntegerField — целое число
views = models.IntegerField()



Например: 0, 10, 150, 1000.

Подойдёт для количества просмотров статьи.
BooleanField — логическое значение
is_published = models.BooleanField()



Может хранить только два значения:
- True — да;
- False — нет.
Например, опубликована статья или нет.
DateTimeField — дата и время
created_at = models.DateTimeField()



Используется для хранения даты и времени создания статьи.

Можно поручить Django автоматически записывать время создания объекта:
created_at = models.DateTimeField(auto_now_add=True)



auto_now_add=True устанавливает дату и время один раз — при первоначальном создании записи.
5. Параметр default
Иногда мы хотим, чтобы поле получало значение автоматически, если пользователь его не указал.

Для этого используется default.
views = models.IntegerField(default=0)is_published = models.BooleanField(default=False)



Что получится?

Когда создаётся статья, Django сможет автоматически установить:
- views = 0;
- is_published = False.
Это удобно: не нужно каждый раз вручную задавать начальное количество просмотров или статус публикации.
6. Разница между null и blank
Это очень важная тема. Даже опытные разработчики иногда путают эти параметры.
null
Отвечает за то, может ли поле хранить отсутствие значения на уровне базы данных.
rating = models.IntegerField(null=True)



null=True разрешает базе данных хранить NULL в этом поле.
blank
Отвечает за то, может ли поле оставаться незаполненным при проверке данных Django.
subtitle = models.CharField(max_length=200, blank=True)



blank=True означает, что Django допускает пустое значение при валидации, например при работе с формами.
Сравним
Параметр	За что отвечает
null=True	Разрешает NULL в базе данных
blank=True	Разрешает пустое значение при валидации

Можно использовать оба параметра:
rating = models.IntegerField(null=True, blank=True)



Тогда поле может быть пустым и при проверке данных, и в базе данных.

Важный нюанс: для текстовых полей CharField и TextField обычно используют blank=True, но не null=True. Пустой текст принято хранить как пустую строку "", а не как NULL.

7. Собираем полноценную модель Post
Теперь объединим изученные знания и создадим модель статьи для нашего блога.

Открой blog/models.py и напиши:
from django.db import modelsclass Post(models.Model):    title = models.CharField(max_length=200)    subtitle = models.CharField(max_length=200, blank=True)    text = models.TextField()    views = models.IntegerField(default=0)    is_published = models.BooleanField(default=False)    rating = models.IntegerField(null=True, blank=True)    created_at = models.DateTimeField(auto_now_add=True)    def __str__(self):        return self.title



Разберём получившуюся модель:
Поле	Что хранит
title	Заголовок статьи
subtitle	Подзаголовок, необязательный
text	Основной текст
views	Количество просмотров, по умолчанию 0
is_published	Статус публикации, по умолчанию False
rating	Оценка, может быть пустой
created_at	Дата и время создания

А что делает этот метод?
def __str__(self):    return self.title



Он возвращает текстовое представление объекта.

Например, если у нас есть статья с названием «Изучаем Django», то при выводе объекта в консоли или админке Django будет показывать это название, а не что-то вроде Post object (1).

Это небольшая, но очень полезная привычка.
8. Как будет выглядеть статья в базе данных?
Представь, что у нас есть три статьи:
id	title	views	is_published
1	Изучаем Django	120	True
2	Что такое Models	45	False
3	Мой первый проект	0	False

Каждая строка — отдельная запись (объект) модели Post.

Каждый столбец — поле модели.

Поле id Django обычно создаёт автоматически, если ты сам не объявил первичный ключ.

И ещё важное уточнение: пока мы только описали модель в models.py. Таблица в базе данных появится после выполнения миграций. Это будет наша тема следующего занятия.

9. Практика ученика
Теперь твоя очередь! Не просто читай — напиши код самостоятельно.
Задание 1 — обязательное
Создай модель Post в blog/models.py со следующими полями:
1. title — короткий текст, максимум 150 символов.
2. text — большой текст.
3. views — целое число, значение по умолчанию 0.
4. is_published — логическое значение, по умолчанию False.
5. created_at — дата и время создания, автоматически.
6. subtitle — короткий текст, может быть пустым.
Добавь метод __str__, который возвращает заголовок статьи.
Задание 2 — проверка понимания
Ответь своими словами:
1. Что такое модель Django?
2. Для чего модель наследуется от models.Model?
3. Чем CharField отличается от TextField?
4. Для чего нужен max_length?
5. Что хранит BooleanField?
6. Что делает default=0?
7. В чём разница между null=True и blank=True?
8. Для чего нужен auto_now_add=True?
9. Что делает метод __str__?
Мини-вызов сенсея
Представь, что мы хотим добавить к статье поле likes, которое хранит количество лайков.
- Какой тип поля выберешь?
- Какое значение установишь по умолчанию?
- Напиши одну строку кода для этого поля.
🔥 Финальный вызов
Представь, что завтра мы создаём модель Comment для комментариев к статьям.

У комментария должны быть:
- текст комментария;
- имя автора;
- количество лайков;
- дата создания;
- статус проверки модератором.
Какие типы полей ты выберешь для каждого пункта?

Контрольная точка Дня 7
Сегодня мы изучили:
- [ ] Что такое Model.
- [ ] models.Model.
- [ ] CharField.
- [ ] TextField.
- [ ] IntegerField.
- [ ] BooleanField.
- [ ] DateTimeField.
- [ ] default.
- [ ] null и blank.

Что прислать сенсею:
1. Код своей модели Post.
2. Ответы на 9 вопросов.
3. Мини-вызов про лайки.
4. Финальный вызов про комментарии.

Ученик, сегодня мы сделали важный шаг: раньше данные нашего блога были просто списками и словарями внутри views.py, а теперь мы учимся описывать их как настоящие модели данных.

Не торопись. Лучше понять каждое поле, чем просто скопировать код.

Жду твою работу. Сенсей готов проверять! 🥋

🥋 День 8 — Migrations
План тренировки:
1. Что такое миграции и зачем они нужны.
2. Как Django связывает модели и базу данных.
3. Команда makemigrations.
4. Файл 0001_initial.py.
5. Команда migrate.
6. Изменение существующей модели.
7. Почему не стоит вручную менять структуру базы данных.
Практический результат: создадим таблицу для модели Post.

1. Вспоминаем прошлый урок
В blog/models.py у нас есть модель примерно такого вида:
from django.db import modelsclass Post(models.Model):    title = models.CharField(max_length=200)    subtitle = models.CharField(max_length=200, blank=True)    text = models.TextField()    views = models.IntegerField(default=0)    is_published = models.BooleanField(default=False)    rating = models.IntegerField(null=True, blank=True)    created_at = models.DateTimeField(auto_now_add=True)    def __str__(self):        return self.title



Мы сообщили Django:

«У меня будет модель Post, у которой есть заголовок, текст, количество просмотров, дата создания и другие поля».

Но есть одна проблема.

Описание модели в Python ещё не означает, что таблица уже создана в базе данных.

Нужно передать Django инструкции, как изменить базу данных.

Для этого существуют миграции.
2. Что такое Migration?
Миграция — это файл с инструкциями для изменения структуры базы данных.

Например, мы создали модель Post.

Django должен понять:
- нужно создать таблицу;
- добавить колонку title;
- добавить колонку text;
- добавить колонку views;
- добавить остальные поля;
- настроить их типы и параметры.
Миграция описывает эти изменения.
Как всё работает
models.py

Описываем модель Post

makemigrations

Django создаёт файл миграции

0001_initial.py

Инструкция по созданию таблицы

migrate

Применяем миграцию

Database

Таблица создана!


Запомни: makemigrations и migrate — это две разные команды. Мы ещё подробно разберём их различие.
3. Первая команда — makemigrations
Открой PowerShell.

Перейди в папку проекта, где находится manage.py.

Согласно нашей настройке, это:
cd D:\django-studying\mysite


Убедись, что виртуальное окружение активировано.

Затем выполни:
py manage.py makemigrations


Что произойдёт?

Django проанализирует модели зарегистрированных приложений и обнаружит изменения, которые ещё не записаны в файлах миграций.

Для нашей модели Post он должен создать первую миграцию приложения blog.

Ожидаемый результат будет примерно таким:
Migrations for 'blog':
  blog\migrations\0001_initial.py
    + Create model Post


Важный момент
Команда makemigrations не создаёт таблицу в базе данных.

Она только создаёт файл с инструкциями.
4. Что такое 0001_initial.py?
Открой папку:
blog/
    migrations/
        __init__.py
        0001_initial.py


Ты увидишь новый файл.

Внутри будет примерно такой код:
from django.db import migrations, modelsclass Migration(migrations.Migration):    initial = True    dependencies = []    operations = [        migrations.CreateModel(            name='Post',            fields=[                ('id', models.BigAutoField(                    auto_created=True,                    primary_key=True,                    serialize=False,                    verbose_name='ID'                )),                ('title', models.CharField(max_length=200)),                ('subtitle', models.CharField(                    blank=True,                    max_length=200                )),                ('text', models.TextField()),                ('views', models.IntegerField(default=0)),                ('is_published', models.BooleanField(default=False)),                ('rating', models.IntegerField(blank=True, null=True)),                ('created_at', models.DateTimeField(auto_now_add=True)),            ],        ),    ]



Это пример, фактический файл может немного отличаться в зависимости от твоей версии Django и модели.

Разберём важные части.

initial = True

Означает, что это начальная миграция приложения.

dependencies = []

Здесь указываются миграции, от которых зависит текущая миграция. У первой миграции нашего приложения зависимостей может не быть.

operations

Самая интересная часть.

Здесь перечислены операции, которые Django должен выполнить.

Например:
migrations.CreateModel(    name='Post',    fields=[        ...    ],)



Это инструкция создать модель Post в базе данных.

Не нужно самостоятельно писать такие файлы — Django генерирует их автоматически.
5. Вторая команда — migrate
Теперь самое интересное.

Мы создали файл миграции, но база данных пока не изменилась.

Чтобы применить миграции, выполни:
py manage.py migrate


Что произойдёт?

Django посмотрит, какие миграции ещё не применены, и выполнит необходимые операции.

В терминале ты увидишь примерно следующее:
Operations to perform:
  Apply all migrations: admin, auth, blog, contenttypes, sessions

Applying blog.0001_initial... OK


Кроме нашей модели Django применит и системные миграции.

Например, приложения auth, admin, contenttypes и sessions используют собственные таблицы.
Запомни различие

makemigrations

Создаёт инструкции в файлах миграций.




migrate

Выполняет инструкции и изменяет базу данных.



6. Как Django узнаёт, какие миграции уже применены?
В базе данных Django создаёт специальную таблицу:
django_migrations


В ней хранится информация о применённых миграциях.

Например, Django может знать, что миграция blog.0001_initial уже применена.

Посмотреть состояние миграций можно командой:
py manage.py showmigrations


Пример результата:
blog
 [X] 0001_initial

auth
 [X] 0001_initial
 [X] 0002_alter_permission_name_max_length


Что означают символы?
- [x] — миграция применена.
- [ ] — миграция ещё не применена.
Это удобно, когда в проекте становится много моделей и миграций.
7. Что будет, если изменить модель?
Представим, что мы решили добавить к статье новое поле — количество лайков.

Открываем blog/models.py:
class Post(models.Model):    title = models.CharField(max_length=200)    subtitle = models.CharField(max_length=200, blank=True)    text = models.TextField()    views = models.IntegerField(default=0)    likes = models.IntegerField(default=0)    is_published = models.BooleanField(default=False)    rating = models.IntegerField(null=True, blank=True)    created_at = models.DateTimeField(auto_now_add=True)    def __str__(self):        return self.title



Мы добавили:
likes = models.IntegerField(default=0)



Но база данных пока не знает об этом поле.

Что делаем?

Шаг 1. Создаём новую миграцию:
py manage.py makemigrations blog


Django обнаружит изменение и создаст следующий файл, например:
blog/migrations/0002_post_likes.py


Внутри будет операция добавления поля likes.

Шаг 2. Применяем миграцию:
py manage.py migrate


Теперь база данных обновлена и в таблице Post появилось новое поле.
Как выглядит изменение
До изменения

Post: title | text | views


Модель изменена + миграция применена


После изменения

Post: title | text | views | likes


Важный нюанс: если ты добавляешь обязательное поле без значения по умолчанию в таблицу, где уже есть записи, Django может попросить указать, чем заполнить это поле для существующих записей.

Именно поэтому нужно внимательно относиться к изменениям моделей.
8. Почему не стоит вручную менять структуру базы данных?
Представим ситуацию:

Ты самостоятельно открыл базу данных и добавил колонку likes.

Но при этом не создал миграцию.

Теперь возникает проблема:
- база данных уже содержит колонку likes;
- модель Django может содержать это поле;
- история миграций не описывает, когда и как оно появилось.
В итоге схема базы данных и история миграций могут разойтись.

Ещё хуже, если над проектом работают несколько разработчиков: у каждого должна быть возможность получить одинаковую структуру базы данных.

Поэтому мы придерживаемся правила:

Сначала меняем модель → создаём миграцию → применяем миграцию.

Миграции также хранятся в системе контроля версий, например Git. Это позволяет другим разработчикам получить те же изменения базы данных.

Не нужно вручную редактировать уже созданные миграции без веской причины. Обычно Django сам генерирует нужные операции.

9. Практика: создаём первую таблицу
Теперь, ученик, переходим от теории к настоящей работе.

Открой терминал в папке, где лежит manage.py.

Шаг 1. Проверь содержимое blog/models.py. Убедись, что там есть модель Post.

Шаг 2. Выполни:
py manage.py makemigrations blog


Шаг 3. Открой папку blog/migrations/ и найди созданный файл 0001_initial.py.

Шаг 4. Выполни:
py manage.py migrate


Шаг 5. Проверь результат:
py manage.py showmigrations blog


У 0001_initial должна появиться отметка [X].

Если миграция blog.0001_initial уже существует и применена, не нужно пытаться создавать её заново. Просто проверь состояние и переходи к следующему заданию.
10. Задания для ученика
Задание 1 — проверка понимания
Ответь своими словами:
1. Что такое миграция Django?
2. Для чего нужна команда makemigrations?
3. Для чего нужна команда migrate?
4. Создаёт ли makemigrations таблицу в базе данных?
5. Что хранится в файле 0001_initial.py?
6. Что означает [X] в результате showmigrations?
7. Что нужно сделать, если мы добавили новое поле в модель?
8. Почему нежелательно вручную изменять структуру базы данных?
Задание 2 — практическое
Добавь в модель Post поле:
likes = models.IntegerField(default=0)



Затем создай и примени миграцию.

Пришли мне:
- обновлённый код models.py;
- название нового файла миграции;
- результат выполнения makemigrations;
- результат выполнения migrate;
- результат showmigrations blog.
Мини-вызов сенсея 🔥
Представь, что ты добавил в Post поле:
subtitle = models.CharField(max_length=200, blank=True)



А потом передумал и удалил его из models.py.

Вопрос: что нужно сделать, чтобы база данных тоже перестала содержать это поле?
Финальный вызов
Представь, что ты работаешь в команде из трёх разработчиков.

Ты добавил новое поле в модель и создал миграцию. Твои коллеги получили обновлённый код проекта.

Вопрос: какие действия должны выполнить коллеги, чтобы их базы данных получили твоё изменение?

🏆 Контрольная точка Дня 8
Сегодня изучаем:
- [ ] Зачем нужны миграции.
- [ ] makemigrations.
- [ ] migrate.
- [ ] 0001_initial.py.
- [ ] Как модель превращается в таблицу.
- [ ] Изменение существующей модели.
- [ ] showmigrations.
- [ ] Почему не стоит вручную менять структуру базы данных.

Главная мысль урока:

models.py описывает структуру данных, миграции описывают изменения этой структуры, а migrate применяет их к базе данных.

Ученик, сегодня ты учишься управлять не просто Python-классами, а настоящей структурой базы данных.

Не спеши, выполняй команды по порядку. Если появится ошибка — присылай её целиком, будем разбирать вместе.

Жду твою работу! Следующая остановка — День 9: Django ORM. 🥋🐍

День 9. Django ORM — работа с базой данных
Новый этап: ORM
 Уровень: начинающий


Цель дня: научиться получать, создавать, фильтровать и считать записи в базе данных с помощью Python, не написав ни одного SQL-запроса вручную.
1. Что такое ORM?
ORM расшифровывается как Object-Relational Mapping — объектно-реляционное отображение.

Проще говоря, ORM позволяет работать с таблицами базы данных через Python-классы и объекты.

Например, у нас есть модель:
class Post(models.Model):    title = models.CharField(max_length=200)    text = models.TextField()    likes = models.IntegerField(default=0)



Django связывает эту модель с таблицей базы данных. Благодаря ORM мы можем обращаться к записям так:
Post.objects.all()



Вместо того чтобы самостоятельно писать SQL.

Запомни три понятия:
- Модель (Post) — описание структуры данных.
- Менеджер (objects) — инструмент для обращения к данным модели.
- QuerySet — набор записей, полученный в результате запроса.
2. Подготовим Django Shell
Открой PowerShell и перейди в папку проекта, где находится manage.py:
cd D:\django-studying\mysite
py manage.py shell


Теперь импортируй модель:
from blog.models import Post



Мы будем выполнять команды прямо в интерактивной оболочке Django.
3. Создаём записи
Создадим первую статью:
Post.objects.create(    title="Моя первая статья",    subtitle="Знакомство с Django ORM",    text="Сегодня я изучаю работу с базой данных.",    is_published=True)



Метод .create() создаёт запись и сразу сохраняет её в базе данных.

Создадим ещё две:
Post.objects.create(    title="Изучаем Python",    subtitle="Основы языка",    text="Python — мощный и удобный язык программирования.",    is_published=True,    likes=10)Post.objects.create(    title="Секретная статья",    subtitle="Пока не опубликована",    text="Эту статью пока никто не должен видеть.",    is_published=False)



Обрати внимание: views, likes и is_published имеют значения по умолчанию, если мы их не указываем.
4. Получаем записи
.all() — получить все записи
Post.objects.all()



Вернётся QuerySet со всеми статьями.
.get() — получить одну конкретную запись
Post.objects.get(id=1)



get() ищет одну запись по условию.

Важно: если запись не найдена, Django выдаст Post.DoesNotExist. Если найдено несколько записей, возникнет Post.MultipleObjectsReturned.
.filter() — отфильтровать записи
Post.objects.filter(is_published=True)



Получим все опубликованные статьи.

Можно фильтровать по нескольким условиям:
Post.objects.filter(is_published=True, likes=10)



Условия здесь объединяются логикой AND: должны выполняться оба.
.exclude() — исключить записи
Post.objects.exclude(is_published=True)



Получим статьи, которые не опубликованы.
5. Полезные методы QuerySet
Метод	Что делает
.count()	Считает количество записей
.exists()	Проверяет, есть ли хотя бы одна запись
.first()	Возвращает первую запись или None
.last()	Возвращает последнюю запись или None

Примеры:
Post.objects.count()Post.objects.filter(is_published=True).exists()Post.objects.first()Post.objects.last()



Обрати внимание: .count() возвращает число, .exists() — True или False, а .first() и .last() возвращают объект модели или None.
6. Важная особенность: QuerySet ленивый
Django не всегда обращается к базе данных сразу после написания запроса.

Например:
posts = Post.objects.filter(is_published=True)



Здесь мы создали QuerySet, но обычно запрос к базе ещё не выполнялся.

Обращение к данным произойдёт, когда результат понадобится, например:
for post in posts:    print(post.title)



Это называется ленивым выполнением запросов.

7. Практика в Django Shell
Выполни команды самостоятельно. После каждой команды посмотри на результат.

Задание 1. Создай статью с названием "ORM — это просто", текстом "Я учусь работать с ORM Django.", количеством лайков 5 и статусом публикации True.

Задание 2. Получи все статьи.

Задание 3. Найди все опубликованные статьи.

Задание 4. Найди статьи, у которых likes равен 10.

Задание 5. Получи количество всех статей.

Задание 6. Проверь, существуют ли неопубликованные статьи.

Задание 7. Получи первую статью.
8. Проверка понимания
Ответь своими словами:
1. Что такое ORM и зачем он нужен?
2. За что отвечает Post.objects?
3. Что возвращает Post.objects.all()?
4. Чем .get() отличается от .filter()?
5. Что произойдёт, если .get() не найдёт запись?
6. Чем .exclude() отличается от .filter()?
7. Как проверить, есть ли опубликованные статьи, не получая весь список?
8. Что означает ленивое выполнение QuerySet?
9. Мини-челлендж
Представь, что ты разрабатываешь блог.

Тебе нужно получить все опубликованные статьи, у которых больше 5 лайков.

Подумай, какой ORM-запрос ты напишешь.

Подсказка: Django позволяет использовать специальные суффиксы __gt, где gt означает greater than — больше.
10. Финальное испытание
Напиши три ORM-запроса:
1. Получить все статьи, кроме опубликованных.
2. Получить количество опубликованных статей.
3. Получить первую опубликованную статью.

План на сегодня: сначала выполни практические задания в Shell, затем пришли мне ответы на вопросы и финальное испытание. Если где-то появится ошибка — не пугайся, разберём её вместе.

Ученик, сегодня ты делаешь важный шаг: начинаешь управлять данными своего приложения, а не просто отображать страницы. Вперёд! 🥋

День 10. CRUD — создание, чтение, обновление и удаление
Продолжаем этап: модели и база данных
Цель урока: научиться не только получать записи через ORM, но и изменять конкретные объекты, сохранять изменения и удалять записи.
1. Что такое CRUD?
CRUD — это четыре базовые операции:
Буква	Операция	Что делает
C	Create	Создаёт запись
R	Read	Читает запись
U	Update	Обновляет запись
D	Delete	Удаляет запись

На примере нашего блога:
- Create — добавить новую статью.
- Read — посмотреть статью.
- Update — изменить заголовок или текст статьи.
- Delete — удалить статью.
2. Подготовка к практике
Открой PowerShell и запусти Django Shell из папки проекта:
cd D:\django-studying\mysite
py manage.py shell


Импортируй модель:
from blog.models import Post



Для удобства создадим учебную запись:
post = Post.objects.create(    title="Учимся работать с CRUD",    subtitle="Практика Django ORM",    text="Сегодня я изучаю создание, чтение, обновление и удаление записей.",    is_published=True,    likes=7)



Переменная post теперь хранит объект созданной статьи.

Важно: запись уже сохранена в базе данных — .create() делает это автоматически.
3. Create — создание записей
Ты уже знаком с .create():
Post.objects.create(    title="Новая статья",    subtitle="Мой блог",    text="Текст новой статьи")



Есть и другой способ — создать объект отдельно, а затем сохранить его:
post = Post(    title="Вторая статья",    subtitle="Ещё одна тема",    text="Изучаем создание объектов")post.save()



В чём разница?
- .create() создаёт объект и сразу сохраняет его.
- Post(...) создаёт объект в памяти Python.
- .save() сохраняет объект в базе данных.
Например:
post = Post(title="Черновик", subtitle="", text="Пока не сохранён")



На этом этапе запись ещё не добавлена в базу. Для этого нужно вызвать:
post.save()



4. Read — чтение записей
Для чтения данных используем уже знакомые методы ORM.

Получить одну статью по ID:
post = Post.objects.get(id=2)



Здесь post — обычный Python-объект модели Post.

Теперь можем обращаться к его полям:
print(post.title)print(post.text)print(post.likes)print(post.is_published)



Можно получить все статьи:
posts = Post.objects.all()for post in posts:    print(post.title)



Или найти статью по названию:
post = Post.objects.get(title="Изучаем Python")



Помни: .get() должен найти ровно одну запись. Если совпадений нет или их несколько, Django выдаст исключение.
5. Update — обновление записей
Это одна из самых важных операций сегодняшнего урока.

Допустим, мы получили статью:
post = Post.objects.get(title="Изучаем Python")



Посмотрим на её лайки:
print(post.likes)



Изменим количество лайков:
post.likes = 25



Изменение пока произошло только в объекте Python. Чтобы сохранить его в базе данных, вызываем:
post.save()



Теперь проверим:
post = Post.objects.get(title="Изучаем Python")print(post.likes)



Результат должен быть:
25


Можно изменить сразу несколько полей:
post.title = "Изучаем Python — обновлённая статья"post.text = "Новый текст статьи."post.is_published = Truepost.save()



Запомни главное: присвоение нового значения полю само по себе не сохраняет изменения в базе. Для этого нужен .save().
6. Delete — удаление записей
Удалить конкретный объект можно методом .delete():
post = Post.objects.get(title="Вторая статья")post.delete()



Django удалит запись из базы данных.

Метод возвращает информацию об удалении: общее количество удалённых объектов и словарь с количеством удалений по моделям.

Например:
(1, {'blog.Post': 1})



Это означает, что удалена одна запись модели Post.

Внимание: удаление записи — реальное изменение базы данных. Перед удалением проверяй, что получил именно нужный объект.
7. Важное сравнение: объект и QuerySet
Есть два способа обновлять и удалять данные. Сегодня сосредоточимся на работе с отдельным объектом, но полезно знать и второй вариант.
Работа с объектом	Работа с QuerySet
post.save()	Post.objects.filter(...).update(...)
post.delete()	Post.objects.filter(...).delete()

Например, можно обновить лайки сразу у всех неопубликованных статей:
Post.objects.filter(is_published=False).update(likes=0)



Но есть нюанс: QuerySet.update() выполняет обновление напрямую в базе и не вызывает метод save() каждого объекта. Поэтому пока в обычных задачах используй знакомую последовательность: получить объект → изменить поле → вызвать .save().

8. Практика в Django Shell
Переходим к тренировке. Выполняй задания по порядку.

Задание 1 — Create

Создай статью со следующими данными:
- Название: "Моя новая статья"
- Подзаголовок: "Практика CRUD"
- Текст: "Я учусь создавать записи в Django."
- Лайки: 3
- Опубликована: False
Сохрани объект в переменную post.

Задание 2 — Read

Выведи название и текст созданной статьи:
print(post.title)print(post.text)



Задание 3 — Update

Измени количество лайков на 15, а статус публикации на True. Не забудь сохранить изменения.

Задание 4 — Проверка

Заново получи эту статью из базы по её ID и выведи количество лайков и статус публикации.

Задание 5 — Delete

Удали созданную тобой учебную статью. Перед удалением проверь её название.
9. Проверка понимания
Ответь своими словами:
1. Что означает CRUD?
2. Чем Post.objects.create() отличается от Post()?
3. Для чего нужен метод .save()?
4. Если написать post.likes = 100, изменится ли запись в базе данных сразу?
5. Как получить статью по ID?
6. Как удалить конкретную статью?
7. Что возвращает метод .delete()?
8. В чём разница между post.save() и QuerySet.update()?
10. Мини-челлендж
Представь, что пользователь поставил статье лайк.

У тебя есть объект статьи:
post = Post.objects.get(id=2)



Напиши код, который:
1. Увеличит количество лайков на один.
2. Сохранит изменение в базе.
3. Выведет новое количество лайков.
Подсказка: сначала измени post.likes, затем вызови .save().
11. Финальное испытание
Напиши последовательность команд, которая:
1. Создаёт статью с названием "Django — мой путь".
2. Получает эту статью из базы.
3. Меняет её название на "Django — мой путь продолжается".
4. Сохраняет изменение.
5. Проверяет новое название.
6. Удаляет эту статью.
Не обязательно писать всё одной строкой — пусть каждая операция будет понятной.

Ученик, сегодня особенно важно не торопиться. Выполни практику, пришли мне команды и результаты Shell, а также ответы на вопросы.

Я проверю каждую операцию, укажу на ошибки и выставлю оценку за День 10.

Помни формулу CRUD:

Create → Read → Update → Delete

Сегодня ты учишься не просто смотреть на данные, а полностью управлять ими. Вперёд! 🥋

День 11. Django Admin — панель администратора
Этап 2: модели и база данных
 Практика в браузере


Цель дня: научиться входить в административную панель Django, регистрировать модель Post и настраивать удобное отображение статей.
1. Что такое Django Admin?
Django Admin — встроенная административная панель Django.

Она позволяет управлять данными приложения через веб-интерфейс, без необходимости каждый раз писать команды ORM.

Например, в нашем блоге администратор сможет:
- создавать статьи;
- просматривать список статей;
- изменять заголовки и тексты;
- удалять статьи;
- искать и фильтровать записи.
Админка уже подключена в проекте благодаря стандартным настройкам Django.

В главном файле mysite/urls.py у нас есть маршрут:
from django.contrib import adminfrom django.urls import include, pathurlpatterns = [    path('admin/', admin.site.urls),    path("", include("blog.urls")),]



Именно эта строка подключает административную панель:
path('admin/', admin.site.urls),



2. Создаём суперпользователя
Чтобы войти в админку, нам нужна учётная запись с правами администратора.

Открой PowerShell в папке проекта:
cd D:\django-studying\mysite


Убедись, что виртуальное окружение активировано, и выполни:
py manage.py createsuperuser


Django попросит указать:
- Username — имя пользователя;
- Email address — электронную почту;
- Password — пароль;
- Password (again) — повтор пароля.
Пример того, как может выглядеть процесс:
Username: admin
Email address: admin@example.com
Password:
Password (again):
Superuser created successfully.


Пароль при вводе не отображается — это нормально.

Используй собственный пароль, не отправляй его мне и не публикуй в чате.
3. Запускаем сервер
Выполни:
py manage.py runserver


Открой в браузере:

http://127.0.0.1:8000/admin/








devtutorial.io


Введи логин и пароль суперпользователя.

Если всё прошло успешно, увидишь административную панель Django.
4. Регистрируем модель Post
Сейчас Django Admin может не показывать нашу модель Post.

Почему? Потому что модель нужно зарегистрировать в административной панели.

Открой файл:
blog/admin.py


Сейчас он, скорее всего, выглядит так:
from django.contrib import admin# Register your models here.



Замени содержимое на:
from django.contrib import adminfrom .models import Postadmin.site.register(Post)



Разберём код:
- from django.contrib import admin — импортируем административный модуль Django.
- from .models import Post — импортируем нашу модель.
- admin.site.register(Post) — регистрируем модель в админке.
Теперь обнови страницу /admin/ в браузере.

Должен появиться раздел Posts или Posts в приложении Blog.








learndjango.com


5. Управляем статьями через браузер
Нажми на Posts.

Ты увидишь список записей из таблицы Post.

Попробуй:
1. Открыть существующую статью.
2. Изменить её заголовок.
3. Изменить количество лайков.
4. Сохранить изменения.
5. Вернуться к списку статей.
6. Создать новую статью через кнопку добавления.
Обрати внимание: Django автоматически создаёт форму редактирования на основе полей модели.

Это одно из главных преимуществ Django Admin.
6. Настраиваем отображение статей через ModelAdmin
А теперь самое интересное! Мы можем настроить, как статьи будут выглядеть в административной панели.

Открой blog/admin.py и замени содержимое следующим кодом:
from django.contrib import adminfrom .models import Post@admin.register(Post)class PostAdmin(admin.ModelAdmin):    list_display = (        "id",        "title",        "is_published",        "views",        "likes",        "created_at",    )    list_filter = (        "is_published",        "created_at",    )    search_fields = (        "title",        "subtitle",        "text",    )    ordering = ("-created_at",)



Разберём каждую настройку.
@admin.register(Post)
Регистрирует модель Post в админке и связывает её с настройками класса PostAdmin.

Это альтернативный способ записи:
admin.site.register(Post, PostAdmin)



Использовать одновременно оба способа для одной модели не нужно.
list_display
Определяет столбцы, которые отображаются в списке статей.
list_display = ("id", "title", "likes")



Например, мы увидим ID статьи, её заголовок и количество лайков.
list_filter
Добавляет фильтры справа от списка записей.
list_filter = ("is_published", "created_at")



Теперь можно быстро выбрать опубликованные или неопубликованные статьи.
search_fields
Добавляет поисковую строку.
search_fields = ("title", "subtitle", "text")



Можно искать статьи по заголовку, подзаголовку или тексту.
ordering
Определяет порядок сортировки:
ordering = ("-created_at",)



Минус перед названием поля означает сортировку по убыванию — сначала новые статьи.

Без минуса сортировка будет по возрастанию.








earthly.dev


Обнови страницу со списком статей. Посмотри, как изменился интерфейс.

Важно: для изменений в admin.py миграции не нужны. Мы изменяем настройки административного интерфейса, а не структуру базы данных.
7. Дополнительная настройка: readonly_fields
Допустим, мы не хотим, чтобы администратор случайно изменил дату создания статьи.

Добавим в PostAdmin:
readonly_fields = ("created_at",)



Теперь дата создания будет доступна для просмотра, но не для редактирования через админку.

Итоговый код:
from django.contrib import adminfrom .models import Post@admin.register(Post)class PostAdmin(admin.ModelAdmin):    list_display = (        "id",        "title",        "is_published",        "views",        "likes",        "created_at",    )    list_filter = ("is_published", "created_at")    search_fields = ("title", "subtitle", "text")    ordering = ("-created_at",)    readonly_fields = ("created_at",)




8. Практическая работа
Теперь твоя очередь, ученик!

Выполни задания последовательно.

Задание 1. Создание администратора

Выполни:
py manage.py createsuperuser


Если суперпользователь уже создан ранее, второй раз создавать его не нужно.

Задание 2. Вход в админку

Запусти сервер:
py manage.py runserver


Открой http://127.0.0.1:8000/admin/ и войди под своим аккаунтом.

Задание 3. Регистрация модели

Настрой blog/admin.py, чтобы модель Post появилась в административной панели.

Задание 4. Настройка отображения

Добавь:
- list_display — заголовок, ID, лайки и статус публикации;
- list_filter — статус публикации;
- search_fields — заголовок и текст;
- ordering — сначала новые статьи.
Задание 5. Работа с записями

Через браузер:
1. Создай новую статью.
2. Измени её заголовок.
3. Измени количество лайков.
4. Удали созданную тобой учебную статью.
9. Проверка понимания
Ответь своими словами:
1. Что такое Django Admin?
2. Для чего нужна команда createsuperuser?
3. За что отвечает admin.site.register(Post)?
4. Что делает декоратор @admin.register(Post)?
5. Для чего используется list_display?
6. Чем list_filter отличается от search_fields?
7. Что означает минус в ordering = ("-created_at",)?
8. Нужны ли миграции после изменения admin.py? Почему?
10. Мини-челлендж
Представь, что ты администратор блога.

Тебе нужно настроить список статей так, чтобы:
- отображались название, количество просмотров и лайков;
- можно было искать по названию и подзаголовку;
- можно было фильтровать по статусу публикации;
- сначала показывались самые популярные статьи по количеству лайков.
Попробуй самостоятельно написать класс PostAdmin для этой задачи.

Подсказка: сортировка по лайкам задаётся через ordering.
11. Финальное испытание
Напиши полный код blog/admin.py, который:
1. Импортирует admin и модель Post.
2. Регистрирует модель через @admin.register(Post).
3. Показывает в списке id, title, likes, views, is_published.
4. Позволяет искать по title и text.
5. Добавляет фильтр по is_published.
6. Сортирует статьи сначала по дате создания от новых к старым.
7. Делает created_at доступным только для чтения.

Что должно получиться к концу дня
Твой результат после Дня 11
Создан суперпользователь

Выполнен вход в Django Admin

Зарегистрирована модель Post

Настроен список статей

Выполнены CRUD-операции через браузер


Ученик, сегодня ты впервые полноценно управляешь своим блогом через браузер. Это уже похоже на настоящее приложение!

Пришли мне код admin.py, результаты практики и ответы на вопросы. Сенсей проверит твою работу и поставит оценку за День 11. 🥋