from django.contrib import admin
from django.urls import path, re_path, include
from hello import views

# Вложенные маршруты для товаров
product_patterns = [
    path("", views.about),  # /products/
    path("new", views.about_html),  # /products/new
    path("top", views.contact_html),  # /products/top
]

urlpatterns = [
    path('admin/', admin.site.urls),

    # Простые маршруты
    path('', views.index, name='home'),
    path('about/', views.about),
    path('contact/', views.contact),

    # Маршруты с HTML
    path('html/', views.index_html),
    path('html/about/', views.about_html),
    path('html/contact/', views.contact_html),

    # Маршруты с параметрами
    path('user/<str:name>/', views.user),
    path('user/<str:name>/<int:age>/', views.user_with_age),

    # Маршруты с параметрами по умолчанию
    path('user-default/', views.user_default),
    path('user-default/<str:name>/', views.user_default),
    path('user-default/<str:name>/<int:age>/', views.user_default),

    # Информация о запросе
    path('request-info/', views.request_info),

    # Параметры строки запроса
    path('user-query/', views.user_query),

    # Переадресация
    path('redirect-about/', views.redirect_about),
    path('redirect-home/', views.redirect_home),

    # Статусные коды
    path('user/<int:id>/', views.user_by_id),
    path('access/<int:age>/', views.check_access),

    # JSON
    path('json/', views.json_example),

    # Куки
    path('set-cookie/', views.set_cookie),
    path('get-cookie/', views.get_cookie),

    # Вложенные маршруты
    path('products/', include(product_patterns)),

    # Регулярные выражения
    re_path(r'^regex/about', views.about),
    re_path(r'^regex/contact', views.contact),
]