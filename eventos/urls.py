from django.urls import path

from eventos import views

app_name = "eventos"

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("informacion", views.informacion, name="informacion"),
    path("evento/<int:pk>/", views.detalle, name="detalle"),
    path("categoria/<int:pk>/", views.categoria, name="categoria"),
    path("acerca", views.acerca, name="acerca"),
    path("blog/", views.blog, name="blog"),
    path("chau/", views.bye, name="chau"),
]
