from django.db import models
from django.conf import settings
from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    # username = models.CharField(max_length=250, unique=True)
    email = models.EmailField(unique=True)
    phone_no = models.CharField(max_length = 10)
    state = models.CharField(max_length=50, blank = True, null = True)
    country = models.CharField(max_length=50, blank = True, null = True)
    city = models.CharField(max_length=50, blank = True, null = True)
    profile_image = models.ImageField(upload_to="profile_image", blank = True, null = True)

    # USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name']

    def __str__(self):
        return self.username


class Post(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    text = models.TextField()
    created_date = models.DateTimeField(default=timezone.now)
    published_date = models.DateTimeField(blank=True, null=True)

    def publish(self):
        self.published_date = timezone.now()
        self.save()

    def __str__(self):
        return self.title






# Create your models here.
