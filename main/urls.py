from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path('elements/', views.elements, name='elements'),
    path('main/', views.main, name='main'),
    path('services/', views.services, name='services'),
    path('single-blog/', views.single_blog, name='single_blog'),
    path('works/', views.works, name='works'),
    path('works-details/', views.works_details, name='works_details'),
    path('index.html', views.home),
    path('about.html', views.about),
    path('blog.html', views.blog),
    path('contact.html', views.contact),
    path('elements.html', views.elements),
    path('main.html', views.main),
    path('services.html', views.services),
    path('Services.html', views.services),
    path('single-blog.html', views.single_blog),
    path('works.html', views.works),
    path('Works.html', views.works),
    path('works_details.html', views.works_details),
]
