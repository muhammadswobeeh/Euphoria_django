from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from django.contrib import admin

class Arrivals(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='arrival_images/')

    def __str__(self):
        return self.title



class Size(models.Model):
    name = models.CharField(max_length=30)
    value = models.CharField(max_length=5, default='S')

    def __str__(self):
        return self.name


class Color(models.Model):
    name = models.CharField(max_length=30)
    hex_code = models.CharField(max_length=7) 

    def __str__(self):
        return self.name


class CategoryList(models.Model):
    GENDER_CHOICES = [
        ('men', 'Men'),
        ('women', 'Women'),
    ]

    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    category_title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='category_images/')

    def __str__(self):
        return f"{self.category_title} - {self.gender.capitalize()}"


class ProductList(models.Model):
    category = models.ForeignKey(CategoryList, on_delete=models.CASCADE, related_name='products')
    title = models.CharField(max_length=100)
    seller = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products-images/')
    rating = models.DecimalField(max_digits=5, decimal_places=1)
    sizes = models.ManyToManyField(Size)
    colors = models.ManyToManyField(Color)

    def __str__(self):  # ✅ Corrected
        return self.title

    def cart_user_count(self):
        # Assuming a reverse relation from CartItem to ProductList is named 'cartitem_set'
        return self.cartitem_set.values('cart__user').distinct().count()

    cart_user_count.short_description = "Users with Product in Cart"



class Brands(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='brand_logos/')

    def __str__(self):
        return self.title



class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductList, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'product')

    def __str__(self):
        return f"{self.user.username} likes {self.product.title}"


class Cart(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart of {self.user.username}"



class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(ProductList, on_delete=models.CASCADE)
    size = models.ForeignKey(Size, on_delete=models.SET_NULL, null=True)
    color = models.ForeignKey(Color, on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ('cart', 'product')

    def __str__(self):
        return f"{self.product.title} ({self.quantity}x) - {self.cart.user.username}"




