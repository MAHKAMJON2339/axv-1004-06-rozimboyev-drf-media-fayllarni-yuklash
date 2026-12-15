# Loyiha: DRF Media Fayllarni Yuklash va Validatsiya Servisi
# Muallif: Ro‘zimboyev Feruzbek Dilmurod o‘g‘li (1004-guruh, 10-sinf)

from django.db import models

class StudentDocument(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to="uploads/documents/%Y/%m/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
