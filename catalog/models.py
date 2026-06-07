from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    available = models.BooleanField(default=True)
    
    
    sizes = models.CharField(
        max_length=100, 
        default="S, M, L, XL", 
        help_text="Введите размеры через запятую, например: S, M, L"
    )

   
    def get_sizes_list(self):
        return [size.strip() for size in self.sizes.split(',') if size.strip()]

    def __str__(self):
        return self.name
