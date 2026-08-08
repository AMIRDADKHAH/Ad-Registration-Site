from rest_framework import serializers
from ..models import Category




class CategorySerializer(serializers.ModelSerializer):
    parent = serializers.BigIntegerField(write_only=True, required=False)
    parent_id = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ("parent", "parent_id" , "title")

    def get_parent_id(self, obj):
        if obj.parent:
            return {
                "id": obj.id,
                "title": obj.parent.title
            }
        else:
            return ""