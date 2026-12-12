from django.db import models

class Product(models.Model):
	name = models.CharField(max_length=100)
	quantity = models.PositiveIntegerField(default = 0)
	create_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.name
# Create your models here.
