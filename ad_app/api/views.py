from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from ..models import Category, Ad, Type
from .serializers import CategorySerializer, AdSerializer, TypeSerializer, SubCategorySerializer
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from .permissions import IsOwnerPermission
from django.db.models import Q
from rest_framework.parsers import MultiPartParser
from drf_spectacular.utils import extend_schema, OpenApiParameter


# Start Category Views
class CategoryListView(APIView):
    def get(self, request:Request) -> Response:
        queryset = Category.objects.filter(parent__isnull=True)
        ser = CategorySerializer(queryset, many=True)

        return Response(ser.data, status=status.HTTP_200_OK)



class CategoryDetailView(APIView):
    def get(self, request:Request, id:int) -> Response:
        queryset = get_object_or_404(Category.objects.filter(parent__isnull=False), id=id)
        ser = SubCategorySerializer(queryset)

        return Response(ser.data, status=status.HTTP_200_OK)



class CategoryCreateView(APIView):
    serializer_class = CategorySerializer
    def post(self, request:Request) -> Response:
        ser = CategorySerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response("Category created.", status=status.HTTP_201_CREATED)

        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)



class CategoryUpdateView(APIView):
    serializer_class = CategorySerializer
    def put(self, request:Request, id:int) -> Response:
        category = get_object_or_404(Category, id=id)
        ser = CategorySerializer(category, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response("Category updated.", status=status.HTTP_201_CREATED)

        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)



class CategoryDeleteView(APIView):
    def delete(self, request:Request, id:int) -> Response:
        query = get_object_or_404(Category, id=id)
        query.delete()

        return Response("Category deleted.", status=status.HTTP_200_OK)
# End Category Views


# Start Category Form Fields View
class CategoryFormView(APIView):
    def get(self, request:Request, id:int) -> Response:
        queryset = get_object_or_404(Type, category=id)
        ser = TypeSerializer(queryset)

        return Response(ser.data, status=status.HTTP_200_OK)
# End Category Form Fields View


# Start Ad Views
class AdListView(APIView):
    def get(self, request:Request) -> Response:
        queryset = Ad.objects.all()
        ser = AdSerializer(queryset, many=True)
        return Response(ser.data, status=status.HTTP_200_OK)


class AdDetailView(APIView):
    def get(self, request:Request, id:int, slug:str) -> Response:
        queryset = get_object_or_404(Ad, id=id, slug=slug)
        ser = AdSerializer(queryset)

        return Response(ser.data, status=status.HTTP_200_OK)


class AdCreateView(APIView):
    serializer_class = AdSerializer
    parser_classes = (MultiPartParser,)
    permission_classes = [IsAuthenticated]
    def post(self, request:Request) -> Response:
        ser = AdSerializer(data=request.data)
        if ser.is_valid():
            ser.validated_data["user"] = request.user
            ser.save()
            return Response("Ad created.", status=status.HTTP_201_CREATED)

        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class AdUpdateView(APIView):
    serializer_class = AdSerializer
    parser_classes = (MultiPartParser,)
    permission_classes = [IsAuthenticated, IsOwnerPermission]
    def put(self, request:Request, id:int) -> Response:
        ad = get_object_or_404(Ad, id=id)
        self.check_object_permissions(request, ad)
        ser = AdSerializer(ad, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response("Ad updated.", status=status.HTTP_200_OK)

        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class AdDeleteView(APIView):
    permission_classes = [IsAuthenticated, IsOwnerPermission]
    def delete(self, request:Request, id:int) -> Response:
        ad = get_object_or_404(Ad, id=id)
        self.check_object_permissions(request, ad)
        ad.delete()

        return Response("Ad deleted.", status=status.HTTP_200_OK)


class AdSearchView(APIView):
    @extend_schema(
        parameters=[
            OpenApiParameter(
                name="q",
                description="Search query",
                required=True,
                type=str,
            )
        ]
    )
    
    def get(self, request:Request) -> Response:
            q = request.GET.get("q")
            if not q:
                return Response("You don't have any key for search")
            
            queryset = Ad.objects.filter(Q(title__icontains=q) | Q(body__icontains=q))
            ser = AdSerializer(queryset, many=True)
            return Response(ser.data, status=status.HTTP_200_OK)
# End Ad Views