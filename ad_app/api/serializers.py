from rest_framework import serializers
from ..models import Category, Ad, Color, Gens
from django.urls import reverse



class AdSerializer(serializers.ModelSerializer):
    color = serializers.PrimaryKeyRelatedField(queryset=Color.objects.all(), write_only=True)
    gens_title = serializers.SlugRelatedField(source="gens", slug_field="title", read_only=True)

    color_title = serializers.SlugRelatedField(source="color", slug_field="title", read_only=True)
    gens = serializers.PrimaryKeyRelatedField(queryset=Gens.objects.all(), write_only=True)


    class Meta:
        model = Ad
        exclude = ("uuid", "slug", "user", "category", "created", "updated")

    def to_representation(self, instance):
        data = super().to_representation(instance)

        return {
            key: value
            for key, value in data.items()
            if value not in [None, ""]
        }



class CategorySerializer(serializers.ModelSerializer):
    parent = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all(), required=False, allow_null=True)
    parent_list = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ("id", "parent", "title", "parent_list")
        read_only_fields = ["id"]

    def get_parent_list(self, obj):
        queryset = obj.category.all()
        ser = CategorySerializer(queryset, many=True)
        return ser.data