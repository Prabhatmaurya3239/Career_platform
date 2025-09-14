

# Register your models here.
from django.contrib import admin
from .models import UserProfile, AptitudeResult, College, Workshop, ChatHistory

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'grade', 'phone']
    list_filter = ['role', 'grade']
    search_fields = ['user__username', 'user__email']

@admin.register(AptitudeResult)
class AptitudeResultAdmin(admin.ModelAdmin):
    list_display = ['user', 'recommended_career', 'created_at']
    list_filter = ['recommended_career', 'created_at']
    search_fields = ['user__username']
    readonly_fields = ['created_at']

@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'stream', 'ranking']
    list_filter = ['city', 'stream']
    search_fields = ['name', 'city']
    ordering = ['ranking']

@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ['title', 'date_time', 'instructor', 'is_active']
    list_filter = ['is_active', 'date_time']
    search_fields = ['title', 'instructor']
    ordering = ['-date_time']
    
@admin.register(ChatHistory)
class ChatHistoryAdmin(admin.ModelAdmin):
    list_display = ['user_id', 'role', 'short_content', 'timestamp']
    list_filter = ['role', 'timestamp']
    search_fields = ['user_id', 'content']
    ordering = ['-timestamp']

    def short_content(self, obj):
        return obj.content[:50]  # sirf pehle 50 chars dikhayega
    short_content.short_description = "Message"