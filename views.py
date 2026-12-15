# Loyiha: DRF Media Fayllarni Yuklash va Validatsiya Servisi
# Muallif: Ro‘zimboyev Feruzbek Dilmurod o‘g‘li (1004-guruh, 10-sinf)

from rest_framework import generics
from rest_framework.parsers import MultiPartParser, FormParser
from .models import StudentDocument
from .serializers import StudentDocumentSerializer

class DocumentUploadListView(generics.ListCreateAPIView):
    queryset = StudentDocument.objects.all().order_by("-uploaded_at")
    serializer_class = StudentDocumentSerializer
    parser_classes = [MultiPartParser, FormParser]
