from django.contrib.sessions.models import Session
from rest_framework import viewsets, mixins
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated

from apps.notification.models import PushToken
from apps.notification.v1.serializers import PushTokenSerializer


class PushTokenViewSet(
    viewsets.GenericViewSet,
    mixins.CreateModelMixin,
):
    """푸시 토큰 뷰셋"""

    queryset = PushToken.objects.all()
    serializer_class = PushTokenSerializer
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        session = Session.objects.filter(
            session_key=self.request.session.session_key
        ).first()
        serializer.save(session=session)

    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
