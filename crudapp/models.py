from django.db import models
from django.contrib.auth.models import User
import string, random

def shortcode():
    length = 5
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars,k=length))

class shorturl(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    original_url = models.URLField()
    short_url= models.CharField(max_length=10,unique=True,default=shortcode)
    added_time = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.original_url.startswith(('http://', 'https://')):
            self.original_url = 'https://' + self.original_url
        super().save(*args, **kwargs)
