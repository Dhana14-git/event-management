from django.db import models
from django.contrib.auth.models import User


class QuoteRequest(models.Model):
    """Model to store client quote requests from the homepage form."""

    # 🔗 Relationship: Each quote belongs to one user
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="quote_requests"
    )

    # Event Type Choices
    EVENT_CHOICES = (
        ('WEDDING', 'Wedding/Marriage'),
        ('BIRTHDAY', 'Birthday Celebration'),
        ('PROMOTION', 'Movie/Product Promotion'),
        ('CORPORATE', 'Corporate Event'),
        ('OTHER', 'Other/Custom Event'),
    )

    # Client Information
    full_name = models.CharField(max_length=100)
    email = models.EmailField()

    # Event Details
    event_type = models.CharField(
        max_length=10,
        choices=EVENT_CHOICES,
        default='OTHER'
    )
    guest_count = models.IntegerField(
        help_text="Estimated number of guests.",
        null=True,
        blank=True
    )
    details = models.TextField(
        help_text="Detailed requirements and date preference."
    )

    # Metadata
    request_date = models.DateTimeField(
        auto_now_add=True,
        help_text="Date and time the request was submitted."
    )

    class Meta:
        verbose_name = "Quote Request"
        verbose_name_plural = "Quote Requests"
        ordering = ['-request_date']

    def __str__(self):
        return f"{self.full_name} - {self.get_event_type_display()} Request"
