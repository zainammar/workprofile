from django.contrib import admin
from .models import Profile
from .models import Category, UserImage, Profile
admin.site.site_header = "Worknearn Admin"
admin.site.site_title = "Worknearn Portal"
admin.site.index_title = "Welcome to Worknearn Dashboard"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'location', 'phone']
    search_fields = ['user__username', 'location']
    list_filter = ['location']


# Register Category
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)  # show the name column in admin
    search_fields = ('name',)  # add search functionality