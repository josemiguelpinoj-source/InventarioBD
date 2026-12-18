from django.contrib.auth import views as auth_views
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register("datos", views.DatoViewSet)

urlpatterns = [
    path("", views.lista, name="lista"),                     # paso 3: la página
    path("api/", include(router.urls)),                      # paso 5: la API
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="InventarioBD/login.html"),
        name="login",
    ),                                                       # paso 7
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),   # paso 7
    path("registro/", views.registro, name="registro"),     # paso 7
]
