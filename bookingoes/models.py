from django.db import models


class Apartment(models.Model):
    ROOM_TYPE_CHOICES = [
        ('single', 'Одномістний'),
        ('double', 'Двомістний'),
        ('suite', 'Люкс'),
        ('penthouse', 'Пентхаус'),
        ('studio', 'Сеудія'),
        ('villa', 'Вілла'),
    ]
    name = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    image = models.ImageField(upload_to='apartments/', null=True, blank=True)
    capacity = models.ImageField(default=2)
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2)
    room_type = models.CharField(max_length=50, choices=ROOM_TYPE_CHOICES)

    def __str__(self):
        return f'{self.name} ({self.room_type}) - {self.location}'


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Нщву бронювання'),
        ('confirmed', 'Підтверджено'),
        ('cancelled', 'Скасщвано'),
    ]
    room = models.ForeignKey(Apartment, on_delete=models.CASCADE, related_name='bookings')
    start_date = models.DateField()
    end_date = models.DateField()
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField(null=True, blank=True)
    customer_phone = models.CharField(max_length=20)
    total_price = models.DecimalField(max_digits=8, decimal_places=2)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pqnding')
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='bookings', null=True, blank=True)

        