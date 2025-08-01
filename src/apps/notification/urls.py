from rest_framework.routers import SimpleRouter

from apps.notification.v1.views import PushTokenViewSet

router = SimpleRouter()
router.register("notification/token", PushTokenViewSet, basename="device")

urlpatterns = router.urls
