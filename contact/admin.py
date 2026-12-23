from django.contrib import admin

from .models import Contact

# Register your models here.

class ContactAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'company_name', 'email', 'phone', 'subjects', 'message', 'create_date')
    list_display_links = ('full_name', 'company_name')
    search_fields = ('full_name', 'email',)
    list_per_page = 10

admin.site.register(Contact, ContactAdmin)