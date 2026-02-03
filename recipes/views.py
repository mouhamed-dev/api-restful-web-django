from django.shortcuts import render
from rest_framework import viewsets
from .models import Category
from .serializers import CategorySerializer


class CategoryViewSet(viewsets.ModelViewSet):
    """ Vue dédiée à la gestion des catégories. Offre une interface RESTful pour effectuer des opérations CRUD sur les instances de la classe Category. """
    queryset = Category.objects.all().order_by('order')
    serializer_class = CategorySerializer
