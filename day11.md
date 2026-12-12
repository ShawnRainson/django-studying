(.venv) PS D:\django-studying\mysite> py manage.py createsuperuser
Username (leave blank to use 'shawn'): admin
Email address: admin@example.com
Password: 
Password (again): 
This password is too short. It must contain at least 8 characters.
This password is too common.
This password is entirely numeric.
Bypass password validation and create user anyway? [y/N]: y
Superuser created successfully.
(.venv) PS D:\django-studying\mysite> py manage.py runserver
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
December 12, 2026 - 04:51:24
Django version 6.1.1, using settings 'mysite.settings'
Starting WSGI development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/6.1/howto/deployment/
[12/Dec/2026 04:51:40] "GET /admin/ HTTP/1.1" 302 0
[12/Dec/2026 04:51:40] "GET /admin/login/?next=/admin/ HTTP/1.1" 200 4307
[12/Dec/2026 04:51:40] "GET /static/admin/css/login.css HTTP/1.1" 200 951
[12/Dec/2026 04:51:40] "GET /static/admin/css/base.css HTTP/1.1" 200 24538
[12/Dec/2026 04:51:40] "GET /static/admin/css/nav_sidebar.css HTTP/1.1" 200 2814
[12/Dec/2026 04:51:40] "GET /static/admin/css/dark_mode.css HTTP/1.1" 200 3583
[12/Dec/2026 04:51:40] "GET /static/admin/css/responsive.css HTTP/1.1" 200 15025
[12/Dec/2026 04:51:40] "GET /static/admin/js/theme.js HTTP/1.1" 200 1708
[12/Dec/2026 04:51:40] "GET /static/admin/img/icon-info.svg HTTP/1.1" 200 630
[12/Dec/2026 04:51:40] "GET /static/admin/img/icon-debug.svg HTTP/1.1" 200 1247
[12/Dec/2026 04:51:40] "GET /static/admin/img/icon-alert.svg HTTP/1.1" 200 684
[12/Dec/2026 04:51:40] "GET /static/admin/img/icon-yes.svg HTTP/1.1" 200 558
[12/Dec/2026 04:51:40] "GET /static/admin/img/icon-no.svg HTTP/1.1" 200 645
[12/Dec/2026 04:51:40] "GET /static/admin/img/icon-debug-dark.svg HTTP/1.1" 200 1247
[12/Dec/2026 04:51:40] "GET /static/admin/img/icon-info-dark.svg HTTP/1.1" 200 630
[12/Dec/2026 04:51:40] "GET /static/admin/img/icon-yes-dark.svg HTTP/1.1" 200 558
[12/Dec/2026 04:51:40] "GET /static/admin/img/icon-no-dark.svg HTTP/1.1" 200 645
[12/Dec/2026 04:51:40] "GET /static/admin/img/icon-alert-dark.svg HTTP/1.1" 200 684
[12/Dec/2026 04:51:40] "GET /static/admin/js/nav_sidebar.js HTTP/1.1" 200 3208
Not Found: /favicon.ico
[12/Dec/2026 04:51:40] "GET /favicon.ico HTTP/1.1" 404 3018
[12/Dec/2026 04:51:50] "POST /admin/login/?next=/admin/ HTTP/1.1" 302 0
[12/Dec/2026 04:51:50] "GET /admin/ HTTP/1.1" 200 6181
[12/Dec/2026 04:51:50] "GET /static/admin/css/dashboard.css HTTP/1.1" 200 442
[12/Dec/2026 04:51:50] "GET /static/admin/img/icon-changelink.svg HTTP/1.1" 200 978
[12/Dec/2026 04:51:50] "GET /static/admin/img/icon-addlink.svg HTTP/1.1" 200 593
D:\django-studying\mysite\blog\admin.py changed, reloading.
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
December 12, 2026 - 04:55:31
Django version 6.1.1, using settings 'mysite.settings'
Starting WSGI development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/6.1/howto/deployment/
[12/Dec/2026 04:55:36] "GET /admin/ HTTP/1.1" 200 7155
[12/Dec/2026 04:56:07] "GET /admin/auth/user/ HTTP/1.1" 200 12645
[12/Dec/2026 04:56:07] "GET /admin/jsi18n/ HTTP/1.1" 200 3342
[12/Dec/2026 04:56:08] "GET /static/admin/css/changelists.css HTTP/1.1" 200 6216
[12/Dec/2026 04:56:08] "GET /static/admin/js/core.js HTTP/1.1" 200 6432
[12/Dec/2026 04:56:08] "GET /static/admin/js/admin/RelatedObjectLookups.js HTTP/1.1" 200 11452
[12/Dec/2026 04:56:08] "GET /static/admin/js/jquery.init.js HTTP/1.1" 200 349
[12/Dec/2026 04:56:08] "GET /static/admin/js/urlify.js HTTP/1.1" 200 9985
[12/Dec/2026 04:56:08] "GET /static/admin/js/prepopulate.js HTTP/1.1" 200 1575
[12/Dec/2026 04:56:08] "GET /static/admin/js/actions.js HTTP/1.1" 200 8999
[12/Dec/2026 04:56:08] "GET /static/admin/js/vendor/jquery/jquery.js HTTP/1.1" 200 285314
[12/Dec/2026 04:56:08] "GET /static/admin/img/search.svg HTTP/1.1" 200 607
[12/Dec/2026 04:56:08] "GET /static/admin/js/filters.js HTTP/1.1" 200 1099
[12/Dec/2026 04:56:08] "GET /static/admin/js/vendor/xregexp/xregexp.js HTTP/1.1" 200 325171
[12/Dec/2026 04:56:08] "GET /static/admin/img/icon-viewlink.svg HTTP/1.1" 200 928
[12/Dec/2026 04:56:08] "GET /static/admin/img/sorting-icons.svg HTTP/1.1" 200 1761
[12/Dec/2026 04:56:08] "GET /static/admin/img/tooltag-add.svg HTTP/1.1" 200 593
[12/Dec/2026 04:57:05] "GET /admin/blog/post/ HTTP/1.1" 200 10747
[12/Dec/2026 04:57:05] "GET /admin/jsi18n/ HTTP/1.1" 200 3342
[12/Dec/2026 04:58:10] "GET /admin/blog/post/5/change/ HTTP/1.1" 200 13136
[12/Dec/2026 04:58:10] "GET /admin/jsi18n/ HTTP/1.1" 200 3342
[12/Dec/2026 04:58:10] "GET /static/admin/css/widgets.css HTTP/1.1" 200 12094
[12/Dec/2026 04:58:10] "GET /static/admin/css/forms.css HTTP/1.1" 200 7951
[12/Dec/2026 04:58:10] "GET /static/admin/js/prepopulate_init.js HTTP/1.1" 200 726
[12/Dec/2026 04:58:10] "GET /static/admin/js/change_form.js HTTP/1.1" 200 677
[12/Dec/2026 04:58:10] "GET /static/admin/img/icon-deletelink.svg HTTP/1.1" 200 707
[12/Dec/2026 05:02:58] "POST /admin/blog/post/5/change/ HTTP/1.1" 302 0
[12/Dec/2026 05:02:58] "GET /admin/blog/post/ HTTP/1.1" 200 11044
[12/Dec/2026 05:02:58] "GET /admin/jsi18n/ HTTP/1.1" 200 3342
[12/Dec/2026 05:03:17] "GET /admin/blog/post/add/ HTTP/1.1" 200 12619
[12/Dec/2026 05:03:17] "GET /admin/jsi18n/ HTTP/1.1" 200 3342
[12/Dec/2026 05:04:58] "POST /admin/blog/post/add/ HTTP/1.1" 302 0
[12/Dec/2026 05:04:58] "GET /admin/blog/post/ HTTP/1.1" 200 11310
[12/Dec/2026 05:04:58] "GET /admin/jsi18n/ HTTP/1.1" 200 3342
D:\django-studying\mysite\blog\admin.py changed, reloading.
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
December 12, 2026 - 05:06:39
Django version 6.1.1, using settings 'mysite.settings'
Starting WSGI development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/6.1/howto/deployment/
[12/Dec/2026 05:06:40] "GET /admin/blog/post/ HTTP/1.1" 200 15239
[12/Dec/2026 05:06:40] "GET /admin/jsi18n/ HTTP/1.1" 200 3342
D:\django-studying\mysite\blog\admin.py changed, reloading.
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
December 12, 2026 - 05:08:16
Django version 6.1.1, using settings 'mysite.settings'
Starting WSGI development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/6.1/howto/deployment/


from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "is_published",
        "views",
        "likes",
        "created_at",
    )

    list_filter = (
        "is_published",
        "created_at",
    )

    search_fields = (
        "title",
        "subtitle",
        "text",
    )

    ordering = ("-created_at",)
    readonly_fields = ("created_at",)


Проверка понимания
Ответь своими словами:
1 Что такое Django Admin? - админка
2 Для чего нужна команда createsuperuser? - создание пользователя с правами администратора
3 За что отвечает admin.site.register(Post)? - регистрация модели в админке
4 Что делает декоратор @admin.register(Post)? - привязывет регистрацию к классу и позволяет делать кастомное отображение и настройку полей в админке
5 Для чего используется list_display? - вывод списка
6 Чем list_filter отличается от search_fields? - первое это фильтры, второе это поиск по полям
7 Что означает минус в ordering = ("-created_at",)? - сортировка по убыванию
8 Нужны ли миграции после изменения admin.py? Почему? - нет, потому-что всё прописывается в интерфейсе, а не в коде