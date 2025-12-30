from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from rest_framework.fields import BooleanField


class UserProfile(AbstractUser):
    user_photo = models.ImageField(null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    age = models.PositiveSmallIntegerField(null=True, blank=True)
    is_official = BooleanField(default=False)
    user_network = models.URLField(null=True, blank=True)
    description = models.TextField()
    date_registered = models.DateField(auto_now_add=True)


class Follow(models.Model):
    following = models.ForeignKey(UserProfile, on_delete=models.CASCADE,related_name='user1')
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE,related_name='user2')
    created_date = models.DateField(auto_now_add=True)

class City(models.Model):
    city_name = models.CharField(max_length=35)

class HashTage(models.Model):
    hashtag_name = models.CharField(max_length=35)

class Post(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE, null=True, blank=True)
    description = models.TextField()
    hashtag = models.ManyToManyField(HashTage,blank=True)
    created_date = models.DateField(auto_now_add=True)
#inlines
class PostContent(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    content = models.FileField()

class PostLike(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user', 'post',)


class Review(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    comment = models.TextField()
    created_date = models.DateTimeField()

class ReviewLike(models.Model):
    review = models.ForeignKey(Review, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    like = models.BooleanField()

    class Meta:
        unique_together = ('user', 'review',)


class Chat(models.Model):
    person = models.ManyToManyField(UserProfile)
    created_date = models.DateField(auto_now_add=True)


class Message(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    text = models.TextField()
    image = models.ImageField(upload_to='images', null=True, blank=True)
    video = models.FileField(upload_to='videos', null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)