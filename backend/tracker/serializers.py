from rest_framework import serializers
from tracker.models import Media


class MediaSerializer(serializers.ModelSerializer):
    rating = serializers.IntegerField(required=False, allow_null=True)

    class Meta:
        model = Media
        fields = [
            "id",
            "title",
            "status",
            "rating",
            "type",
            "description",
        ]
