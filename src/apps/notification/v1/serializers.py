from rest_framework import serializers

from apps.notification.models import PushToken


class PushTokenSerializer(serializers.ModelSerializer):
    """푸시 토큰 시리얼라이저"""

    token = serializers.CharField(help_text="FCM 토큰", write_only=True)

    def save(self, **kwargs):
        session = kwargs.pop("session")
        self.instance, is_create = PushToken.objects.get_or_create(
            session=session,
            defaults=self.validated_data,
        )
        if not is_create and self.instance.token != self.validated_data["token"]:
            self.instance.token = self.validated_data["token"]
            self.instance.save()

    class Meta:
        model = PushToken
        fields = ["id", "token", "created_at"]
