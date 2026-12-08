(.venv) PS D:\django-studying\mysite> py manage.py shell
13 objects imported automatically (use -v 2 for details).

Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
Python 3.14.7 (tags/v3.14.7:823f032, Aug  5 2026, 10:51:32) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
(InteractiveConsole)
>>> from blog.models import Post
>>> Post.objects.create()
<Post: >
>>> q   
Traceback (most recent call last):
  File "<console>", line 1, in <module>
NameError: name 'q' is not defined
>>>  
KeyboardInterrupt
>>> 
KeyboardInterrupt
>>> 
KeyboardInterrupt
>>> 
KeyboardInterrupt
>>> 
KeyboardInterrupt
>>> 
 *  History restored 

PS D:\django-studying> cd mysite 
PS D:\django-studying\mysite> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& d:\django-studying\.venv\Scripts\Activate.ps1)
(.venv) PS D:\django-studying\mysite> py manage.py shell
13 objects imported automatically (use -v 2 for details).

Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
Python 3.14.7 (tags/v3.14.7:823f032, Aug  5 2026, 10:51:32) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
(InteractiveConsole)
>>> from blog.models import Post
>>> Post.objects.create(title="Моя первая статья", subtitle="Знакомство с Django ORM", text="Сегодня я изучаю работу с базой данных", is_published=true)
Traceback (most recent call last):
  File "<console>", line 1, in <module>
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> Post.objects.create(title="Изучаем Python", subtitle="Основы языка", text="Python — мощный и удобный язык программирования.", is_published=True, likes=10)
<Post: Изучаем Python>
>>> Post.objects.create(title="Секретная статья", subtitle="Пока не опубликована", text="Эту статью пока никто не должен видеть.", is_published=False) 
<Post: Секретная статья>
>>> Post.objects.all()
<QuerySet [<Post: >, <Post: Изучаем Python>, <Post: Секретная статья>]>
>>> Post.objects.get(id=1)
<Post: >
>>> Post.ohjects.get(id=2)
Traceback (most recent call last):
  File "<console>", line 1, in <module>
AttributeError: type object 'Post' has no attribute 'ohjects'. Did you mean: 'objects'?
>>> Post.objects.filter(is_published=true)
Traceback (most recent call last):
  File "<console>", line 1, in <module>
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> Post.objects.filter(is_published=True)
<QuerySet [<Post: Изучаем Python>]>
>>> Post.objects.filter(is_published=True, likes=10)
<QuerySet [<Post: Изучаем Python>]>
>>> Post.objects.exclude(is_published=True)
<QuerySet [<Post: >, <Post: Секретная статья>]>
>>> Post.objects.create(title="ORM — это просто", text="Я учусь работать с ORM Django", likes=5, is_published=True)
<Post: ORM — это просто>
>>> Post.objects.all()
<QuerySet [<Post: >, <Post: Изучаем Python>, <Post: Секретная статья>, <Post: ORM — это просто>]>
>>> Post.objects.filter(is_published=True)
<QuerySet [<Post: Изучаем Python>, <Post: ORM — это просто>]>
>>> Post.objects.filter(likes=10)
<QuerySet [<Post: Изучаем Python>]>
>>> Post.objects.count()
4
>>> Post.objects.exists(is_published=False)
Traceback (most recent call last):
  File "<console>", line 1, in <module>
  File "D:\django-studying\.venv\Lib\site-packages\django\db\models\manager.py", line 87, in manager_method
    return getattr(self.get_queryset(), name)(*args, **kwargs)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
TypeError: QuerySet.exists() got an unexpected keyword argument 'is_published'
>>> Post.objects.first()
<Post: >
>>> 

Проверка понимания
Ответь своими словами:
1 Что такое ORM и зачем он нужен? - Способ работы с базой данной в Django
2 За что отвечает Post.objects? - обращение к объектам модели Post
3 Что возвращает Post.objects.all()? - все объекты
4 Чем .get() отличается от .filter()? - первый ищет по id, а filter отфильтровывает по какому либо параметру
5 Что произойдёт, если .get() не найдёт запись? - сообщит об этом
6 Чем .exclude() отличается от .filter()? - он исключает 
7 Как проверить, есть ли опубликованные статьи, не получая весь список? - filter(is_published=True)
8 Что означает ленивое выполнение QuerySet? - Выполнение запроса

Мини-челлендж
Представь, что ты разрабатываешь блог.

Тебе нужно получить все опубликованные статьи, у которых больше 5 лайков.

Подумай, какой ORM-запрос ты напишешь.

Подсказка: Django позволяет использовать специальные суффиксы __gt, где gt означает greater than — больше.

Post.objects.filter(is_published=True, likes=5)

Финальное испытание

>>>  Post.objects.filter(is_published=False)
  File "<console>", line 1
    Post.objects.filter(is_published=False)
IndentationError: unexpected indent
>>> Post.objects.count(is_published=True))   
  File "<console>", line 1
    Post.objects.count(is_published=True))
                                         ^
SyntaxError: unmatched ')'
>>> Post.objects.count(is_published=True) 
Traceback (most recent call last):
  File "<console>", line 1, in <module>
  File "D:\django-studying\.venv\Lib\site-packages\django\db\models\manager.py", line 87, in manager_method
    return getattr(self.get_queryset(), name)(*args, **kwargs)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
TypeError: QuerySet.count() got an unexpected keyword argument 'is_published'
>>> Post.objects.first(is_published=True)
Traceback (most recent call last):
  File "<console>", line 1, in <module>
  File "D:\django-studying\.venv\Lib\site-packages\django\db\models\manager.py", line 87, in manager_method
    return getattr(self.get_queryset(), name)(*args, **kwargs)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
TypeError: QuerySet.first() got an unexpected keyword argument 'is_published'- Не знаю почему, выдаёт только ошибки