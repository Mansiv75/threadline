from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Organization, Team, User


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'slug', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['name', 'organization', 'is_active', 'created_at']
    list_filter = ['is_active', 'organization', 'created_at']
    search_fields = ['name', 'description', 'organization__name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'full_name', 'organization', 'is_organization_admin', 'is_active']
    list_filter = ['is_active', 'is_staff', 'is_organization_admin', 'organization', 'created_at']
    search_fields = ['username', 'first_name', 'last_name', 'email', 'organization__name']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Organization Info', {
            'fields': ('organization', 'teams', 'is_organization_admin')
        }),
        ('Profile Info', {
            'fields': ('phone', 'avatar', 'timezone')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Organization Info', {
            'fields': ('organization', 'teams', 'is_organization_admin')
        }),
        ('Profile Info', {
            'fields': ('phone', 'avatar', 'timezone')
        }),
    )