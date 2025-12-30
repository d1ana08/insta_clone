from .models import *
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('first_name','last_name', 'username', 'email', 'password',
                  'phone_number',)
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user



class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class UserProfileListSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'user_photo', 'age', 'date_registered']

class UserProfileDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['user_photo','user_network','phone_number', 'description', 'date_registered']

class FollowSerializers(serializers.ModelSerializer):
    class Meta:
        model = Follow
        fields = ['created_date', 'following', 'follower']

class CitySerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']

class HashTageSerializers(serializers.ModelSerializer):
    class Meta:
        model = HashTage
        fields = ['hashtag_name']

class PostSerializers(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['user', 'city', 'hashtag', 'description', 'created_date']

class PostContentSerializers(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = ['content', 'post']

class PostLikeSerializers(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = ['user','like', 'post']

class ReviewListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['user','comment', 'parent', 'created_date']

class ReviewDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['user','comment', 'created_date']

class ReviewLikeListSerializers(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = ['like', 'user', 'review']

class ReviewLikeDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = ['like', 'review']