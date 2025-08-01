from django.contrib import admin

from apps.notification.models import PushToken


@admin.register(PushToken)
class PushTokenAdmin(admin.ModelAdmin):
    list_display = ["session", "token", "created_at"]
    list_filter = ["created_at"]
    search_fields = ["session__session_key"]
    ordering = ["-id"]
