from django.contrib import admin
from .models import About, Contact

@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ['photo', 'description', 'created_at', 'updated_at']
    list_display_links = ['photo']


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['__str__']

    def has_add_permission(self, request):
        # Contact 페이지는 하나뿐
        return not Contact.objects.exists()
