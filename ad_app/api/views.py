from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from ..models import Category, Ad, Type
from .serializers import CategorySerializer, AdSerializer, TypeSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404


# Start Category Views
class CategoryListView(APIView):
    def get(self, request:Request) -> Response:
        queryset = Category.objects.filter(parent__isnull=True)
        ser = CategorySerializer(queryset, many=True)

        return Response(ser.data, status=status.HTTP_200_OK)



class CategoryDetailView(APIView):
    def get(self, request:Request, id:int) -> Response:
        queryset = get_object_or_404(Category.objects.filter(parent__isnull=True), id=id)
        ser = CategorySerializer(queryset)

        return Response(ser.data, status=status.HTTP_200_OK)



class CategoryCreateView(APIView):
    def post(self, request:Request) -> Response:
        ser = CategorySerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response("Category created.", status=status.HTTP_201_CREATED)

        return Response(ser.errors)



class CategoryUpdateView(APIView):
    def put(self, request:Request, id:int) -> Response:
        category = get_object_or_404(Category, id=id)
        ser = CategorySerializer(category, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response("Category updated.", status=status.HTTP_201_CREATED)

        return Response(ser.errors)



class CategoryDeleteView(APIView):
    def delete(self, request:Request, id:int) -> Response:
        query = get_object_or_404(Category, id=id)
        query.delete()

        return Response("Category deleted.", status=status.HTTP_200_OK)
# End Category Views


# Start Category Form Fields View
class CategoryFormView(APIView):
    def get(self, request:Request, id:int) -> Response:
        queryset = get_object_or_404(Type, id=id)
        ser = TypeSerializer(queryset)

        return Response(ser.data, status=status.HTTP_200_OK)
# End Category Form Fields View


# Start Ad Category Views
class AdListView(APIView):
    def get(self, request:Request) -> Response:
        queryset = Ad.objects.all()
        ser = AdSerializer(queryset, many=True)
        return Response(ser.data, status=status.HTTP_200_OK)