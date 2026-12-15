# Loyiha: DRF Media va Hujjatlar Yuklash/Validatsiya Servisi
# Muallif: Ro‘zimboyev Feruzbek Dilmurod o‘g‘li (1004-guruh, 10-sinf)
from django.db import models
from django.contrib.auth.models import User

class UploadedDocument(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to="documents/%Y/%m/", blank=True, null=True)
    file_type = models.CharField(max_length=30, default="PDF")
    size_kb = models.PositiveIntegerField(default=0)
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="documents_items")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"UploadedDocument #{self.pk}"
