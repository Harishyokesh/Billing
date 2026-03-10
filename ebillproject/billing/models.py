from django.db import models

class Bill(models.Model):

    customer_name = models.CharField(max_length=100)
    email = models.EmailField()
    product = models.CharField(max_length=200)
    amount = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name
