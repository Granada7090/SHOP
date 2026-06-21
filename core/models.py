from django.db import models
from django.utils.text import slugify

class Shop(models.Model):
    title = models.CharField(max_length=700)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.URLField(max_length=500)
    amazon_link = models.URLField(max_length=500)
    slug = models.SlugField(unique=True, blank=True)  # Añade esto
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title[:50])  # Crea un slug del título
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title