from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from django.utils import timezone
from organizations.models import User


class AuditLog(models.Model):
    """Model for storing audit logs of system actions"""
    
    ACTION_CHOICES = [
        ('create', 'Create'),
        ('read', 'Read'),
        ('update', 'Update'),
        ('delete', 'Delete'),
        ('login', 'Login'),
        ('logout', 'Logout'),
        ('search', 'Search'),
        ('export', 'Export'),
        ('import', 'Import'),
        ('upload', 'Upload'),
        ('download', 'Download'),
        ('share', 'Share'),
        ('permission_change', 'Permission Change'),
        ('settings_change', 'Settings Change'),
    ]
    
    actor = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='audit_logs',
        help_text="User who performed the action"
    )
    action = models.CharField(
        max_length=50,
        choices=ACTION_CHOICES,
        help_text="Type of action performed"
    )
    
    # Generic foreign key to the target object
    target_content_type = models.ForeignKey(
        ContentType,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    target_object_id = models.PositiveIntegerField(null=True, blank=True)
    target = GenericForeignKey('target_content_type', 'target_object_id')
    
    # Additional metadata
    meta = models.JSONField(
        default=dict,
        blank=True,
        help_text="Additional metadata about the action"
    )
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    # Organization context
    organization = models.ForeignKey(
        'organizations.Organization',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='audit_logs'
    )
    
    class Meta:
        db_table = 'audit_logs'
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['actor', 'timestamp']),
            models.Index(fields=['action', 'timestamp']),
            models.Index(fields=['organization', 'timestamp']),
            models.Index(fields=['target_content_type', 'target_object_id']),
            models.Index(fields=['timestamp']),
        ]
    
    def __str__(self):
        actor_name = self.actor.username if self.actor else 'System'
        target_name = str(self.target) if self.target else 'Unknown'
        return f"{actor_name} {self.get_action_display()} {target_name} at {self.timestamp}"
    
    @classmethod
    def log_action(cls, actor, action, target=None, meta=None, organization=None, 
                   ip_address=None, user_agent=None):
        """Convenience method to create an audit log entry"""
        return cls.objects.create(
            actor=actor,
            action=action,
            target=target,
            meta=meta or {},
            organization=organization,
            ip_address=ip_address,
            user_agent=user_agent
        )