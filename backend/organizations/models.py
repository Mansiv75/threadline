from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class Organization(models.Model):
    """Multi-tenant organization model"""
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'organizations'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Team(models.Model):
    """Team model within an organization"""
    name = models.CharField(max_length=255)
    organization = models.ForeignKey(
        Organization, 
        on_delete=models.CASCADE, 
        related_name='teams'
    )
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'teams'
        unique_together = ['name', 'organization']
        ordering = ['name']
    
    def __str__(self):
        return f"{self.organization.name} - {self.name}"


class User(AbstractUser):
    """Extended user model with multi-tenant support"""
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='users',
        null=True,
        blank=True
    )
    teams = models.ManyToManyField(
        Team,
        related_name='members',
        blank=True
    )
    phone = models.CharField(max_length=20, blank=True)
    avatar = models.URLField(blank=True)
    timezone = models.CharField(max_length=50, default='UTC')
    is_organization_admin = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users'
    
    def __str__(self):
        return f"{self.username} ({self.organization.name if self.organization else 'No Org'})"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username