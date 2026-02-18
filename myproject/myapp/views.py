import operator
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Recipe
from .serializers import RecipeSerializer





@api_view(["GET"])
def get_data(request):
    page = int(request.GET.get('page'))
    limit=int(request.GET.get('limit'))
    start = (page - 1) * limit
    end=start + limit


    queryset = Recipe.objects.all()

    serializer = RecipeSerializer(queryset, many=True)
    return Response(serializer.data[start:end])


@api_view(["GET"])
def get_search(request):
    title = request.GET.get("title")
    cuisine = request.GET.get("cuisine")
    rating = request.GET.get("rating")
    calories=request.GET.get("calories")
    total_time=request.GET.get("total_time")

    alldata = Recipe.objects.all()

    if title:
        alldata = alldata.filter(title__icontains=title)

    if cuisine:
        alldata = alldata.filter(cuisine__icontains=cuisine)

    if rating:
        if rating.startswith(">="):
            alldata = alldata.filter(rating__gte=float(rating[2:]))

        elif rating.startswith("<="):
            alldata = alldata.filter(rating__lte=float(rating[2:]))

        elif rating.startswith(">"):
            alldata = alldata.filter(rating__gt=float(rating[1:]))

        elif rating.startswith("<"):
            alldata = alldata.filter(rating__lt=float(rating[1:]))

        elif rating.startswith("="):
            alldata = alldata.filter(rating=float(rating[1:]))
    
    if total_time:
        if total_time.startswith(">="):
            alldata = alldata.filter(total_time__gte=int(total_time[2:]))

        elif total_time.startswith("<="):
            alldata = alldata.filter(total_time__lte=int(total_time[2:]))

        elif total_time.startswith(">"):
            alldata = alldata.filter(total_time__gt=int(total_time[1:]))

        elif total_time.startswith("<"):
            alldata = alldata.filter(total_time__lt=int(total_time[1:]))

        elif total_time.startswith("="):
            alldata = alldata.filter(total_time=int(total_time[1:]))
    
    if calories:
        serializer = RecipeSerializer(alldata, many=True)
        data = serializer.data

        if calories[:2] in [">=", "<="]:
            operator_symbol = calories[:2]
            value = int(calories[2:])
        else:
            operator_symbol = calories[0]
            value = int(calories[1:])

        filtered = []

        for recipe in data:
            recipe_calories = int(
            recipe["nutrients"]["calories"].split()[0]
            )

            if operator_symbol == ">":
                condition = recipe_calories > value
            elif operator_symbol == "<":
                condition = recipe_calories < value
            elif operator_symbol == ">=":
                condition = recipe_calories >= value
            elif operator_symbol == "<=":
                condition = recipe_calories <= value
            elif operator_symbol == "=":
                condition = recipe_calories == value

            if condition:
                filtered.append(recipe)

        return Response(filtered)
    return Response(alldata.data)

        

def home(request):
    return HttpResponse("Hello")