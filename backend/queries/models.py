from django.db import models
from django.contrib.postgres.fields import ArrayField
from django.utils import timezone
from organizations.models import Organization, User


class SavedQuery(models.Model):
    """Model for storing saved search queries"""
    
    SCHEDULE_CHOICES = [
        ('none', 'No Schedule'),
        ('hourly', 'Hourly'),
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
    ]
    
    name = models.CharField(max_length=255)
    query_text = models.TextField(help_text="The search query text")
    vector = ArrayField(
        models.FloatField(),
        size=None,
        null=True,
        blank=True,
        help_text="Vector representation of the query for similarity search"
    )
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='saved_queries'
    )
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='saved_queries'
    )
    schedule = models.CharField(
        max_length=20,
        choices=SCHEDULE_CHOICES,
        default='none'
    )
    is_active = models.BooleanField(default=True)
    last_run = models.DateTimeField(null=True, blank=True)
    next_run = models.DateTimeField(null=True, blank=True)
    run_count = models.PositiveIntegerField(default=0)
    alert_threshold = models.FloatField(
        default=0.8,
        help_text="Similarity threshold for triggering alerts"
    )
    max_results = models.PositiveIntegerField(default=10)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'saved_queries'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['organization', 'is_active']),
            models.Index(fields=['schedule', 'next_run']),
            models.Index(fields=['created_by']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.organization.name})"
    
    def update_last_run(self):
        """Update the last run timestamp and increment run count"""
        self.last_run = timezone.now()
        self.run_count += 1
        self.save(update_fields=['last_run', 'run_count'])


class Alert(models.Model):
    """Model for storing query alerts when matches are found"""
    
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    saved_query = models.ForeignKey(
        SavedQuery,
        on_delete=models.CASCADE,
        related_name='alerts'
    )
    match_document = models.ForeignKey(
        'documents.Document',
        on_delete=models.CASCADE,
        related_name='alerts'
    )
    match_chunk = models.ForeignKey(
        'documents.DocumentChunk',
        on_delete=models.CASCADE,
        related_name='alerts',
        null=True,
        blank=True
    )
    score = models.FloatField(help_text="Similarity score of the match")
    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES,
        default='medium'
    )
    sent_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    read_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='read_alerts'
    )
    read_at = models.DateTimeField(null=True, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    
    class Meta:
        db_table = 'alerts'
        ordering = ['-sent_at']
        indexes = [
            models.Index(fields=['saved_query', 'sent_at']),
            models.Index(fields=['is_read', 'sent_at']),
            models.Index(fields=['severity', 'sent_at']),
        ]
    
    def __str__(self):
        return f"Alert: {self.saved_query.name} - {self.match_document.title} (score: {self.score:.3f})"
    
    def mark_as_read(self, user):
        """Mark alert as read by a user"""
        self.is_read = True
        self.read_by = user
        self.read_at = timezone.now()
        self.save(update_fields=['is_read', 'read_by', 'read_at'])