import qrcode
from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.contrib.sessions.models import Session
from django.db import models
from django.utils import timezone
from django_otp.plugins.otp_totp.models import TOTPDevice
from uuid_extensions import uuid7


class UserManager(BaseUserManager):
    """User Manager"""

    def create_user(self, email, password=None, **extra_fields) -> "User":
        """Create basic user"""
        if not email:
            raise ValueError("required email")

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields) -> "User":
        """Create superuser"""
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is False:
            raise ValueError("required is_staff=True")
        if extra_fields.get("is_superuser") is False:
            raise ValueError("required is_superuser=True")

        user = self.create_user(email, password, **extra_fields)

        # TOTP 디바이스 생성
        totp_device = TOTPDevice.objects.create(
            user=user, name=f"{user.email}_totp", confirmed=True
        )

        # QR 코드 생성 및 콘솔 출력
        provisioning_uri = totp_device.config_url
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(provisioning_uri)
        qr.make(fit=True)

        # 콘솔에 QR 코드를 ASCII 아트로 출력
        print("\n" + "=" * 50)
        print(f"TOTP QR Code for superuser: {user.email}")
        print("=" * 50)
        qr.print_ascii(invert=True)
        print("=" * 50)
        print(f"Manual entry key: {totp_device.key}")
        print(f"Provisioning URI: {provisioning_uri}")
        print("=" * 50 + "\n")

        return user


class User(AbstractBaseUser, PermissionsMixin):
    """User"""

    uuid = models.UUIDField(
        default=uuid7,
        unique=True,
        editable=False,
        verbose_name="UUID",
    )
    email = models.EmailField(
        unique=True,
        verbose_name="Email",
    )
    is_verified = models.BooleanField(
        default=False,
        verbose_name="Email Verified",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Is Active",
    )
    is_staff = models.BooleanField(
        default=False,
        verbose_name="Is Staff",
    )
    date_joined = models.DateTimeField(
        default=timezone.now,
        verbose_name="Date Joined",
    )

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

    class Meta:
        db_table = "user"
        verbose_name = "User"
        verbose_name_plural = "Users"


class UserSession(models.Model):
    """사용자 세션"""

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="sessions",
    )
    session = models.OneToOneField(
        Session,
        on_delete=models.CASCADE,
        related_name="user",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At",
    )

    class Meta:
        db_table = "user_session"
        verbose_name = "User Session"
        verbose_name_plural = "User Sessions"
        unique_together = ["user", "session"]
