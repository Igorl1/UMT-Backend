from django.urls.conf import path, include
from tracker import views
from rest_framework.routers import DefaultRouter
from tracker.api import MediaViewSet

router = DefaultRouter()
router.register(r"media", MediaViewSet, basename="media")

app_name = "tracker"

urlpatterns = [
    path("", views.MediaListView.as_view(), name="tracker_home"),
    path("add/", views.MediaAddView.as_view(), name="add_media"),
    path("edit/<int:pk>/", views.MediaEditView.as_view(), name="edit_media"),
    path("delete/<int:pk>/", views.MediaDeleteView.as_view(), name="delete_media"),
    path("api/", include(router.urls)),
]
