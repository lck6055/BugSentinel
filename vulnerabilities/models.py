from django.db import models
from scans.models import Scan

class Vulnerability(models.Model):
    SEVERITY_CHOICES = [
        ("HIGH", "High"),
        ("MEDIUM", "Medium"),
    ]

    scan = models.ForeignKey(Scan, on_delete=models.CASCADE, related_name="vulnerabilities")
    file_path = models.CharField(max_length=500)
    line_number = models.IntegerField()
    vulnerability_type = models.CharField(max_length=255)
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES)
    code_snippet = models.TextField()

    def __str__(self):
        return f"{self.vulnerability_type} - {self.severity}"