from django.db import models

class CompanyAudit(models.Model):
    company_name = models.CharField(max_length=200)
    website_url = models.URLField()
    status = models.CharField(max_length=50, default="Pending")
    last_checked = models.DateTimeField(auto_now=True)