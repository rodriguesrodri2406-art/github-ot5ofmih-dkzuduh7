from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TimeViewSet, JogadorViewSet, PeladaViewSet

router = DefaultRouter()
router.register(r'times', TimeViewSet, basename='time')
router.register(r'jogadores', JogadorViewSet, basename='jogador')
router.register(r'peladas', PeladaViewSet, basename='pelada')

urlpatterns = [
    path('', include(router.urls)),
]
