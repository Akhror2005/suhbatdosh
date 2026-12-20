from django.db import models

class Character(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(unique=True)
    tagline = models.CharField(max_length=180, blank=True)
    description = models.TextField(blank=True)
    system_prompt = models.TextField()
    avatar_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self): return self.name
