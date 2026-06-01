from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from datetime import datetime
import random
from django.views.decorators.csrf import csrf_exempt
# from .models import Post, Contact, Product
import json
from django.db.models import Q

@csrf_exempt
def home(request):
    return render(request, 'home.html')

def contacts(request):
    return render(request, 'contacts.html')

def about(request):
    return render(request, 'about.html')

def layout(request):
    return render(request, 'layout.html')

# @csrf_exempt
# def home(request):
#     if request.method == 'GET':
#         # posts = Post.objects.all()
#         # contacts = Contact.objects.all()
#         # name = request.GET.get('name')
#         # age = request.GET.get('age')
#         # data = {
#         #     'name':name,
#         #     'age':age
#         # }
#         # content = {
#         #     "data": posts,
#         #     "user": contacts
#         # }
#         # print(posts)
#         return render(request, 'home.html')
#     elif request.method == 'POST':
#         if not request.body:
#             return JsonResponse({"error": "No data"}, status=400)
#         try:
#             data = json.loads(request.body)
#             title = data.get("title")
#             if title:
#                 Post.objects.create(title=title)
#                 return JsonResponse({"title": title}, status=201)
#             return JsonResponse({"error": "No title in JSON"}, status=400)
#         except Exception as e:
#             return JsonResponse({"error": str(e)}, status=400)

# def test(request):
    # Product.objects.create(title='milk', price=10)
    # Product.objects.create(title='orange', price=25)
    # Product.objects.create(title='apple', price=5)
    # Product.objects.create(title='tomatoes', price=43)

    # product = Product.objects.get(id=3)
    # print(product)

    #SELECT * FROM products WHERE title = 'tomatoes'
    # product = Product.objects.filter(title='tomatoes')
    # print(product)

    # product = Product.objects.filter(price__gt=20) #больше 20
    # print(product)

    # product = Product.objects.filter(price__gte=20) #больше 20 >=
    # print(product)

    # product = Product.objects.filter(price__lt=20)  #меньше 20
    # print(product)

    # product = Product.objects.filter(title__contains='to')
    # print(product)

    # product = Product.objects.filter(Q(title='orange') | Q(price__lt=20)) # Или
    # print(product)

    # product = Product.objects.last()
    # print(product)

    # product = Product.objects.order_by('price')
    # print(product)

    # product = Product.objects.order_by('-price')
    # print(product)
    # return HttpResponse('Ok')