from django.urls import path, include
from .views import (UserProfileListAPIView, UserProfileDetailAPIView, FollowViewSet, CityViewSet, HashTageViewSet,
                    PostViewSet, PostContentViewSet, PostLikeViewSet, ReviewListAPIView, ReviewLikeListAPIView,
                    RegisterView, LoginView, LogoutView)
from rest_framework.routers import DefaultRouter, SimpleRouter


router = SimpleRouter()
router.register(f'hashtage', HashTageViewSet)
router.register(f'postcontent', PostContentViewSet)
router.register(f'follows', FollowViewSet)
router.register(f'city', CityViewSet)
router.register(f'post', PostViewSet)
router.register(f'post_like', PostLikeViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('users/', UserProfileListAPIView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('review/', ReviewListAPIView.as_view(), name='review_list'),
    path('review_like/', ReviewLikeListAPIView.as_view(), name='reviewlike_list'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout')
]

