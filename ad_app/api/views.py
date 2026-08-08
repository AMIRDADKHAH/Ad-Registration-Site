from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from ..models import Category
from .serializers import CategorySerializer
from rest_framework import status



class CategoryListView(APIView):
    def get(self, request:Request) -> Response:
        queryset = Category.objects.all()
        ser = CategorySerializer(queryset, many=True)

        return Response(ser.data, status=status.HTTP_200_OK)