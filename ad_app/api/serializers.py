from rest_framework import serializers
from ..models import Category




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