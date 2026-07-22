from django.urls import path
from .feeds import LatestPostsFeed
from . import views
app_name = 'blog'
urlpatterns = [
    path('', views.post_list, name='post_list'),
    # path('', views.PostListView.as_view(), name='post_list'),

    # Specific/static routes first to avoid being caught by the slug catch-all
    path('feed/', LatestPostsFeed(), name='post_feed'),
    path('search/', views.post_search, name='post_search'),

    # Category and ID-based actions next
    path('category/<slug:category_slug>/', views.post_list, name='post_list_by_category'),
    path('<int:post_id>/share/', views.post_share, name='post_share'),
    path(
        '<int:post_id>/comment/', views.post_comment, name='post_comment'
    ),

    # Finally, the post detail slug catch-all
    path('<slug:post>/', views.post_detail, name='post_detail'),
]
