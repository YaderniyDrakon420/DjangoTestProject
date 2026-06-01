# from django.contrib import admin
# from .models import Post, Product
# from .models import Contact
#
# admin.site.register(Post)
# admin.site.register(Contact)
# admin.site.register(Product)

from django.contrib import admin
from .models import Restaurant, RestaurantImage, Specialization

admin.site.register(Restaurant)
admin.site.register(RestaurantImage)
admin.site.register(Specialization)