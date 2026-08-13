from rest_framework import serializers
from account_app.models import User
from ad_app.api.serializers import AdSerializer



class UserSerializer(serializers.ModelSerializer):
    ads = AdSerializer(many=True, read_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('phone', "password", "email", "ads")

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

    
    def update(self, instance, validated_data):
        password = validated_data.pop("password", None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.set_password(password)

        instance.save()

        return instance