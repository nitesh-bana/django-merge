from django.urls import path
from .views import PostCreateView, PostEditView, ProfileDetailUpdateView, RegisterView,LoginView,LogoutView,CommentCreateView

urlpatterns = [
    path('signup/', RegisterView.as_view(), name='api_signup'),
    path('login/', LoginView.as_view(), name='api_login'),
    path('logout/', LogoutView.as_view(), name='api_logout'),
    path('posts/create/', PostCreateView.as_view(), name='api-post-create'),
    path('posts/edit/<int:pk>/', PostEditView.as_view(), name='api-post-edit'),
    path('posts/comments/<int:post_id>/', CommentCreateView.as_view(), name='api-comment-create'),
    path('profile/', ProfileDetailUpdateView.as_view(), name='api-profile-detail-update'),



]
