from django.http import HttpResponse, HttpResponseRedirect, HttpResponsePermanentRedirect, JsonResponse
from django.http import HttpResponseNotFound, HttpResponseForbidden, HttpResponseBadRequest


# 1. Простые представления
def index(request):
    return HttpResponse("Главная")


def about(request):
    return HttpResponse("О сайте")


def contact(request):
    return HttpResponse("Контакты")


# 2. Представления с HTML
def index_html(request):
    return HttpResponse("<h2>Главная</h2>")


def about_html(request):
    return HttpResponse("<h2>О сайте</h2>")


def contact_html(request):
    return HttpResponse("<h2>Контакты</h2>")


# 3. Представления с параметрами URL
def user(request, name):
    return HttpResponse(f"<h2>Имя: {name}</h2>")


def user_with_age(request, name, age):
    return HttpResponse(f"<h2>Имя: {name} Возраст: {age}</h2>")


# 4. Представления с параметрами по умолчанию
def user_default(request, name="Undefined", age=0):
    return HttpResponse(f"<h2>Имя: {name} Возраст: {age}</h2>")


# 5. Получение данных запроса
def request_info(request):
    host = request.META.get("HTTP_HOST", "Не определен")
    user_agent = request.META.get("HTTP_USER_AGENT", "Не определен")
    path = request.path

    return HttpResponse(f"""
    <p>Host: {host}</p>
    <p>Path: {path}</p>
    <p>User-agent: {user_agent}</p>
    """)


# 6. Параметры строки запроса
def user_query(request):
    age = request.GET.get("age", 0)
    name = request.GET.get("name", "Undefined")
    return HttpResponse(f"<h2>Имя: {name} Возраст: {age}</h2>")


# 7. Переадресация
def redirect_about(request):
    return HttpResponseRedirect("/about")


def redirect_home(request):
    return HttpResponsePermanentRedirect("/")


# 8. Статусные коды
def user_by_id(request, id):
    people = ["Tom", "Bob", "Sam"]
    if id in range(0, len(people)):
        return HttpResponse(people[id])
    else:
        return HttpResponseNotFound("Пользователь не найден")


def check_access(request, age):
    if age not in range(1, 111):
        return HttpResponseBadRequest("Некорректные данные")
    if age > 17:
        return HttpResponse("Доступ разрешен")
    else:
        return HttpResponseForbidden("Доступ заблокирован: недостаточно лет")


# 9. JSON ответ
def json_example(request):
    return JsonResponse({"name": "Tom", "age": 38})


# 10. Куки
def set_cookie(request):
    username = request.GET.get("username", "Undefined")
    response = HttpResponse(f"Hello {username}")
    response.set_cookie("username", username)
    return response


def get_cookie(request):
    username = request.COOKIES.get("username", "Не установлено")
    return HttpResponse(f"Hello {username}")