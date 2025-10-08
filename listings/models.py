from django.db import models
from datetime import datetime
from doctors.models import Doctor
from . choices import district_choices, room_choices, night_choices

# Create your models here.
class Listing(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.DO_NOTHING)
    title = models.CharField(max_length=200)
    address = models.CharField(max_length=200,default='address ..')
    district = models.CharField(max_length=50,choices=district_choices.items())
    description = models.TextField(blank = True)
    services = models.CharField(max_length=200,default='services ..')
    service = models.IntegerField(default=1)
    screens = models.CharField(max_length=200,default='screens ..')
    screen = models.IntegerField(default=1)
    professionals = models.CharField(max_length=200,default='professionals ..')
    professional = models.IntegerField(default=1)
    rooms = models.IntegerField(default=1)
    photo_main = models.ImageField(upload_to='photos/%Y/%m/%d/')
    photo_1 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank = True)
    photo_2 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank = True)
    photo_3 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank = True)
    photo_4 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank = True)
    photo_5 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank = True)
    photo_6 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank = True)
    is_published = models.BooleanField(default=True)
    list_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-list_date',)
        indexes = [models.Index(fields=['list_date'])]

    def __str__(self):
        return self.title

