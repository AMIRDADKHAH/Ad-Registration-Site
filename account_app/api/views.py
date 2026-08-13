from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from .serializers import UserSerializer
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from account_app.models import User
from django.shortcuts import get_object_or_404


class UserCreateView(APIView):
    serializer_class = UserSerializer
    def post(self, request: Request) -> Response:
        ser = UserSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response("User created", status=status.HTTP_201_CREATED)

        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = UserSerializer
    def get(self, request: Request) -> Response:
        user = request.user
        ser = UserSerializer(user)
        return Response(ser.data, status=status.HTTP_200_OK)

    def put(self, request: Request) -> Response:
        print(request.user)
        ser = UserSerializer(request.user, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            print(ser.data)
            return Response("User updated", status=status.HTTP_200_OK)

        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request: Request) -> Response:
        obj = get_object_or_404(User, phone=request.user)
        obj.delete()

        return Response("User deleted", status=status.HTTP_200_OK)


class UserListView(APIView):
    def get(self, request: Request) -> Response:
        queryset = User.objects.all()
        ser = UserSerializer(queryset, many=True)
        return Response(ser.data, status=status.HTTP_200_OK)


class UserDetailView(APIView):
    def get(self, request: Request, id:int) -> Response:
        queryset = get_object_or_404(User, id=id)
        ser = UserSerializer(queryset)
        return Response(ser.data, status=status.HTTP_200_OK)