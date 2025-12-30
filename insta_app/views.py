from django.shortcuts import render
from rest_framework import viewsets, generics, status
from .models import UserProfile, Follow, City, HashTage, Post, PostContent, PostLike, Review, ReviewLike

from .serializers import (UserProfileListSerializers, UserProfileDetailSerializers, FollowSerializers,
                          CitySerializers,HashTageSerializers,
                          PostSerializers, PostContentSerializers, PostLikeSerializers, ReviewListSerializers,
                          ReviewLikeListSerializers, UserLoginSerializer, UserRegisterSerializer)
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class RegisterView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class LoginView(TokenObtainPairView):
    serializer_class = UserLoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileListSerializers

    def get_queryset(self):
         return UserProfile.objects.filter(id=self.request.user.id)


class UserProfileDetailAPIView(generics.RetrieveAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileDetailSerializers

   # def get_queryset(self):
       # return UserProfile.objects.filter(id=self.request.user.id)

class FollowViewSet(viewsets.ModelViewSet):
    queryset = Follow.objects.all()
    serializer_class = FollowSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['created_date']
    search_fields = ['following', 'follower']


class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['city_name']
    search_fields = ['city_name']


class HashTageViewSet(viewsets.ModelViewSet):
    queryset = HashTage.objects.all()
    serializer_class = HashTageSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['hashtag_name']
    search_fields = ['hashtag_name']


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializers

class PostContentViewSet(viewsets.ModelViewSet):
    queryset = PostContent.objects.all()
    serializer_class = PostContentSerializers

class PostLikeViewSet(viewsets.ModelViewSet):
    queryset = PostLike.objects.all()
    serializer_class = PostLikeSerializers

class ReviewListAPIView(generics.ListAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewListSerializers
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['comment', 'created_date']

class ReviewLikeListAPIView(generics.ListAPIView):
    queryset = ReviewLike.objects.all()
    serializer_class = ReviewLikeListSerializers