# Loyiha: DRF Media Fayllarni Yuklash va Validatsiya Servisi
# Muallif: Ro‘zimboyev Feruzbek Dilmurod o‘g‘li (1004-guruh, 10-sinf)

import os
from rest_framework import serializers
from .models import StudentDocument

ALLOWED_EXTS = {".pdf", ".png", ".jpg", ".jpeg", ".zip"}
MAX_SIZE_BYTES = 5 * 1024 * 1024

class StudentDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentDocument
        fields = ["id", "title", "file", "uploaded_at"]

    def validate_file(self, f):
        ext = os.path.splitext(f.name)[1].lower()
        if ext not in ALLOWED_EXTS:
            raise serializers.ValidationError(f"Ruxsat etilmagan format: {ext}")
        if f.size > MAX_SIZE_BYTES:
            raise serializers.ValidationError("Fayl hajmi 5 MB dan oshmasligi kerak.")
        return f
