from django.contrib import admin
from .models import UserProfiles 
# Register your models here.
@admin.register(UserProfiles)
class UserProfiles(admin.ModelAdmin):
    list_display = [
         'user','bio'
    ]

    list_filter = ["user","bio"]
    search_fields = ["user"]

