(.venv) PS D:\django-studying\mysite> py manage.py shell
13 objects imported automatically (use -v 2 for details).

Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
Python 3.14.7 (tags/v3.14.7:823f032, Aug  5 2026, 10:51:32) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
(InteractiveConsole)
>>> from blog.models import Post
>>> post = Post.objects.create(title="Учимся работать с CRUD", subtitle="Практика Django ORM", text="Сегодня я изучаю создание, чтение, обновление и удаление записей.", is_published=True, likes=7)
>>> post = Post.objects.create(title="Моя новая статья", subtitle="Практика CRUD", text="Я учусь создавать записи в Django.", likes = 5, is_published=False)
>>> print(post.title)
Моя новая статья
>>> print(post.text)
Я учусь создавать записи в Django.
>>> post.likes = 15
>>> post.is_published = True
>>> post.save()
>>> print(post.likes)
15
>>> print(post.is_published)
True
>>> print(post.title)
Моя новая статья
>>> post.delete() 
(1, {'blog.Post': 1})

Проверка понимания
Ответь своими словами:
1 Что означает CRUD? - Create, Read, Update, Delete
2 Чем Post.objects.create() отличается от Post()? - первое создаёт статью, а второе необходимо загнать в переменную
3 Для чего нужен метод .save()? - сохранить созданный объект или его изменения
4 Если написать post.likes = 100, изменится ли запись в базе данных сразу? - нет, после save да
5 Как получить статью по ID? - get
6 Как удалить конкретную статью? - get(id).delete()
7 Что возвращает метод .delete()? - удалённый объект
8 В чём разница между post.save() и QuerySet.update()? - первый сохраняет изменения, а второй сообзает о них

Мини-челлендж
Представь, что пользователь поставил статье лайк.

У тебя есть объект статьи:
post = Post.objects.get(id=2)



Напиши код, который:
1. Увеличит количество лайков на один. - post.likes += 1
2. Сохранит изменение в базе. - post.save()
3. Выведет новое количество лайков. - print(post.likes)
Подсказка: сначала измени post.likes, затем вызови .save().

Финальное испытание
>>> newPost = Post.objects.create(title="Django - мой путь")
>>> print(newPost)
Django - мой путь
>>> newPost.title = "Django - мой путь продолжается"
>>> newPost.save()
>>> print(newPost)
Django - мой путь продолжается
>>> newPost.delete()
(1, {'blog.Post': 1})