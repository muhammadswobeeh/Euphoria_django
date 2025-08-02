from django.contrib import admin
from .models import Arrivals, CategoryList, Brands, Size, Color  ,ProductList,Wishlist
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from django.contrib.auth.models import User
from django.contrib import admin
from .models import Cart, CartItem


class ArrivalsAdmin(admin.ModelAdmin):
    list_display=["id","title","image"]

admin.site.register(Arrivals,ArrivalsAdmin)



class CategoryListAdmin(admin.ModelAdmin):
    list_display=["id","gender","category_title","image"]

admin.site.register(CategoryList,CategoryListAdmin)



class ProductListAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "category", "image", "cart_user_count"]

admin.site.register(ProductList,ProductListAdmin)


class BrandsAdmin(admin.ModelAdmin):
    list_display=["id","title","image"]

admin.site.register(Brands,BrandsAdmin)




admin.site.register(Size)
admin.site.register(Color)



admin.site.register(Wishlist)






from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from django.contrib.auth.models import User
from .models import Cart, CartItem, ProductList, Size, Color

# Inline for CartItem (inside Cart)
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ('product', 'size', 'color', 'quantity')
    can_delete = False

# Cart admin to view CartItems
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']
    inlines = [CartItemInline]

# Inline for Cart (inside User)
class CartInline(admin.StackedInline):
    model = Cart
    can_delete = False
    show_change_link = True
    verbose_name_plural = 'User Cart'

# Extend User admin to include Cart
class CustomUserAdmin(DefaultUserAdmin):
    inlines = [CartInline]

# Replace default User admin with custom one
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
