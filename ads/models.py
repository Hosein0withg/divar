from django.conf import settings
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    parent = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        related_name='children',
        on_delete=models.CASCADE,
    )

    def __str__(self) -> str:
        return self.name


class Ad(models.Model):
    STATUS_PENDING = 'pending'
    STATUS_PUBLISHED = 'published'
    STATUS_DENIED = 'denied'
    STATUS_ARCHIVED = 'archived'
    STATUS_EXPIRED = 'expired'
    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending'),
        (STATUS_PUBLISHED, 'Published'),
        (STATUS_DENIED, 'Denied'),
        (STATUS_ARCHIVED, 'Archived'),
        (STATUS_EXPIRED, 'Expired'),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='ads',
        on_delete=models.CASCADE,
    )
    category = models.ForeignKey(
        Category,
        related_name='ads',
        on_delete=models.PROTECT,
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.PositiveBigIntegerField(null=True, blank=True)
    city = models.CharField(max_length=80)
    neighborhood = models.CharField(max_length=120, blank=True)
    share_contact_info = models.BooleanField(default=False)
    latitude = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    longitude = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    status = models.CharField(
        max_length=16,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )
    denial_reason = models.TextField(blank=True)
    published_at = models.DateTimeField(null=True, blank=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    featured_until = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class AdImage(models.Model):
    ad = models.ForeignKey(Ad, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='ads/%Y/%m/')
    size_bytes = models.PositiveBigIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)


class Report(models.Model):
    ad = models.ForeignKey(Ad, related_name='reports', on_delete=models.CASCADE)
    reporter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='reports',
        on_delete=models.CASCADE,
    )
    reason = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_reviewed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['ad', 'reporter'], name='unique_ad_report'),
        ]


class Favorite(models.Model):
    ad = models.ForeignKey(Ad, related_name='favorites', on_delete=models.CASCADE)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='favorites',
        on_delete=models.CASCADE,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['ad', 'user'], name='unique_ad_favorite'),
        ]