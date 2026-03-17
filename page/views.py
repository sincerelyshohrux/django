from multiprocessing import context

from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

data=[
    {"id":1,"name":'olma','quantity':20,'ulchash':'kg','price':25000},
    {"id":1,"name":'nok','quantity':15,'ulchash':'kg','price':55000},
    {"id":1,"name":'banan','quantity':20,'ulchash':'kg','price':35000},
    {"id":1,"name":'tarvuz','quantity':20,'ulchash':'dona','price':65000},
]

def get_product(request):
    company = 'Best Company'
    branch = ['Tashkent', 'Samarqand', 'Buxoro']
    context = {
        'company': company,
        'branch': branch,
        'data': data
    }
    return render(request, 'menu.htm', context)

# def detail_product(request, id):
#     for new in data:
#         for key, value in new.items():
