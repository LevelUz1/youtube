
from django.db import models


class TimeStampedModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Photo(TimeStampedModel):
    title = models.CharField(max_length=200)
    photo = models.ImageField(upload_to='photos')

    def __str__(self):
        return self.title


class Video(TimeStampedModel):
    title = models.CharField(max_length=200)
    video = models.FileField(upload_to='videos')

    def __str__(self):
        return self.title


class Music(TimeStampedModel):
    title = models.CharField(max_length=200)
    music = models.FileField(upload_to='musics')

    def __str__(self):
        return self.title


class File(TimeStampedModel):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='files')

    def __str__(self):
        return self.title
