from django.db import models

# Create your models here.
class Inquiry(models.Model):

    INQUIRY_TYPE_CHOICES =[
        ("individual", "Individual"),
        ("business", "Business"),
        ]
    inquiry_type = models.CharField(max_length=10, choices=INQUIRY_TYPE_CHOICES)
    
    full_name = models.CharField(max_length=151)
    email = models.EmailField()
    project_details = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
    estimated_budget = models.CharField(max_length=128)
    business_name = models.CharField(max_length=151, null=True, blank=True)

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = "Inquiry"
        verbose_name_plural = "Inquiries"