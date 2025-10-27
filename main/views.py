from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.core.paginator import Paginator
from datetime import datetime

POSTS = [
	{"id": 1, "title": "Введение в Django", "author": "Admin", "created": datetime(2025, 1, 5, 14, 30),
	 "content": "Основы фреймворка Django."},
	{"id": 2, "title": "Маршрутизация URL", "author": "Admin", "created": datetime(2025, 2, 10, 9, 15),
	 "content": "Пути, include и конвертеры."},
	{"id": 3, "title": "Шаблоны и контекст", "author": "Editor", "created": datetime(2025, 3, 1, 12, 0),
	 "content": "Передача данных в DTL."},
	{"id": 4, "title": "Формы и валидация", "author": "Editor", "created": datetime(2025, 4, 18, 16, 45),
	 "content": "Работа с формами в Django."},
	{"id": 5, "title": "Статика и медиа", "author": "Admin", "created": datetime(2025, 5, 22, 18, 20),
	 "content": "Подключение CSS и изображений."},
	{"id": 6, "title": "ORM основы", "author": "Admin", "created": datetime(2025, 6, 3, 10, 5),
	 "content": "Модели и запросы."},
	{"id": 7, "title": "Админ-панель", "author": "Editor", "created": datetime(2025, 7, 14, 11, 40),
	 "content": "Настройка и расширение."},
	{"id": 8, "title": "Тестирование", "author": "QA", "created": datetime(2025, 8, 2, 15, 10),
	 "content": "Пишем тесты для приложения."},
	{"id": 9, "title": "Деплой", "author": "DevOps", "created": datetime(2025, 9, 9, 20, 0),
	 "content": "Подготовка к продакшену."},
	{"id": 10, "title": "Оптимизация", "author": "DevOps", "created": datetime(2025, 10, 1, 8, 55),
	 "content": "Кэширование и производительность."}
]


def index(request):
	return render(request, 'main/index.html')


def about(request):
	context = {"title": "О нас", "description": "Мы разрабатываем учебные примеры на Django."}
	return render(request, 'main/about.html', context)


def time_view(request):
	now = datetime.now()
	return render(request, 'main/time.html', {"time": now})


def user_profile(request, user_id):
	return JsonResponse({"id": user_id, "name": f"User {user_id}"})


def blog(request):
	paginator = Paginator(POSTS, 3)
	page_num = request.GET.get("page") or 1
	page_obj = paginator.get_page(page_num)
	return render(request, 'main/blog_list.html', {"page_obj": page_obj})


def blog_post(request, post_id):
	post = get_object_or_404(POSTS, id=post_id) if isinstance(POSTS, list) else None
	if not post:
		post = next((p for p in POSTS if p["id"] == post_id), None)
		if not post:
			return render(request, 'main/404.html', status=404)
	related = [p for p in POSTS if p["id"] != post_id][:3]
	return render(request, 'main/blog_detail.html', {"post": post, "related": related})
