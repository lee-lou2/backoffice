from django.contrib.auth import get_user_model
from django.contrib.auth.signals import user_logged_in
from django.contrib.sessions.models import Session
from django.dispatch import receiver

from apps.user.models import UserSession

User = get_user_model()


@receiver(user_logged_in, sender=User)
def create_user_session(sender, request, user, **kwargs):
    """로그인 시 UserSession 생성"""

    if request and hasattr(request, "session"):
        session_key = request.session.session_key
        if session_key:
            try:
                session = Session.objects.get(session_key=session_key)
                UserSession.objects.get_or_create(user=user, session=session)
            except Session.DoesNotExist:
                pass
