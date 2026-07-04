from django.db import models


class Violation(models.Model):
    image = models.ImageField(upload_to='violations/')
    processed_image = models.ImageField(
        upload_to='processed/',
        blank=True,
        null=True
    )

    helmet_detected = models.BooleanField(default=False)
    remarks = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)