from django.contrib import admin

from .models import Job, Application, CustomPage

@admin.register(CustomPage)
class CustomPageAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'created_by', 'created_at')
    prepopulated_fields = {'slug': ('title',)}

admin.site.register(Job)
admin.site.register(Application)
