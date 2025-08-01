from django.contrib.sessions.models import Session
from django.db import models


class PushToken(models.Model):
    """푸시 토큰"""

    session = models.OneToOneField(
        Session,
        on_delete=models.CASCADE,
        related_name="push_token",
        verbose_name="세션",
    )
    token = models.CharField(
        max_length=255,
        unique=True,
        verbose_name="FCM Token",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At",
    )

    def __str__(self):
        return self.token

    class Meta:
        db_table = "push_token"
        verbose_name = "Push Token"
        verbose_name_plural = "Push Tokens"
