from rest_framework import serializers
from ..models import Category, Ad, Color, Gens, Type
from account_app.models import User
from django.urls import reverse



class AdSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all(), write_only=True)

    color = serializers.PrimaryKeyRelatedField(queryset=Color.objects.all(), write_only=True, required=False)
    color_title = serializers.SlugRelatedField(source="color", slug_field="title", read_only=True)

    gens = serializers.PrimaryKeyRelatedField(queryset=Gens.objects.all(), write_only=True, required=False)
    gens_title = serializers.SlugRelatedField(source="gens", slug_field="title", read_only=True)

    class Meta:
        model = Ad
        exclude = ("uuid", "slug", "created", "updated", "user")
        extra_kwargs = {
            "image1": {"required": False},
            }

    def get_url(self, obj):
        return reverse("ad_app_api:ad_detail_api", kwargs={"id": obj.id, "slug": obj.slug})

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


class SubCategorySerializer(serializers.ModelSerializer):
    ads = AdSerializer(many=True)
    class Meta:
        model = Category
        fields = ("id", "parent", "title", "ads")



class ChoiceSerializer(serializers.Serializer):
    id = serializers.BigIntegerField()
    title = serializers.CharField()


class TypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Type
        fields = ("field_list",)

    def to_representation(self, instance):
        data = super().to_representation(instance)

        fields = ["title", "body", "address", "image1", "image2", "image3"]
        fields.extend(data.get("field_list"))

        result = []

        for field_name in fields:
            field = Ad._meta.get_field(field_name)

            item = {
                "name": field.name,
                "type": field.get_internal_type(),
                "required": not field.null,
            }

            if field.choices:
                item["type"] = "choice"
                item["choices"] = [
                    {
                        "value": value
                    }
                    for value, label in field.choices
                ]
            elif item["type"] == "ForeignKey":
                related_model = field.remote_field.model
                ser = ChoiceSerializer(related_model.objects.all(), many=True)
                item["choices"] = ser.data

            result.append(item)

        return {"fields": result}