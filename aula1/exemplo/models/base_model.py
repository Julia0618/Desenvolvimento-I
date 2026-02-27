from django.db import models
# inicio base
class BaseModel(models.Model):
    class Meta:
        abstract = True
        app_label = 'exemplo'