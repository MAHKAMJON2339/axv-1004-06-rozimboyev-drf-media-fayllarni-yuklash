# Loyiha: DRF Media va Hujjatlar Yuklash/Validatsiya Servisi
# Muallif: Ro‘zimboyev Feruzbek Dilmurod o‘g‘li (1004-guruh, 10-sinf)
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UploadedDocumentViewSet, RegisterView

router = DefaultRouter()
router.register(r"documents", UploadedDocumentViewSet, basename="documents")

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="api-register"),
    path("", include(router.urls)),
]
