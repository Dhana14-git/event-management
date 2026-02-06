from django.contrib import admin
from .models import QuoteRequest

@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    """
    Custom admin configuration for the QuoteRequest model.
    Displays relevant fields, search options, filters, and read-only metadata.
    """

    # Fields displayed in the list view
    list_display = ('full_name', 'email', 'event_type', 'guest_count', 'request_date')

    # Fields that can be searched in the admin
    search_fields = ('full_name', 'email', 'details')

    # Filters in the sidebar for easy sorting
    list_filter = ('event_type', 'request_date')

    # Fields that cannot be edited after creation
    readonly_fields = ('request_date',)

    # Arrangement of fields in the detail view
    fieldsets = (
        (None, {
            'fields': ('full_name', 'email', 'details')
        }),
        ('Event Information', {
            'fields': ('event_type', 'guest_count', 'request_date')
        }),
    )
