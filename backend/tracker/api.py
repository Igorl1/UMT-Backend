from django.db import models
from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from tracker.models import Media
from tracker.serializers import MediaSerializer
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt


@method_decorator(csrf_exempt, name="dispatch")
class MediaViewSet(viewsets.ModelViewSet):
    serializer_class = MediaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return Media.objects.none()
        if not self.request.user.is_authenticated:
            return Media.objects.none()
        return Media.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=["get"], url_path="stats")
    def stats(self, request):
        qs = self.get_queryset()
        total = qs.count()
        by_status = (
            qs.values("status").order_by("status").annotate(count=models.Count("id"))
        )
        return Response({"total": total, "by_status": list(by_status)})
