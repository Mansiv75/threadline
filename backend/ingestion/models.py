from django.db import models
from django.utils import timezone
from organizations.models import Organization, User


class IngestionJob(models.Model):
    """Model for tracking document ingestion jobs"""
    
    JOB_TYPE_CHOICES = [
        ('document_upload', 'Document Upload'),
        ('url_crawl', 'URL Crawl'),
        ('api_sync', 'API Sync'),
        ('bulk_import', 'Bulk Import'),
        ('reprocess', 'Reprocess'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('running', 'Running'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
    ]
    
    type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='ingestion_jobs'
    )
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_ingestion_jobs'
    )
    started_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    logs = models.JSONField(default=dict, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    error_message = models.TextField(blank=True)
    documents_processed = models.PositiveIntegerField(default=0)
    documents_failed = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'ingestion_jobs'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['organization', 'status']),
            models.Index(fields=['type', 'status']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.get_type_display()} - {self.get_status_display()} ({self.organization.name})"
    
    @property
    def duration(self):
        """Calculate job duration if both start and end times are available"""
        if self.started_at and self.finished_at:
            return self.finished_at - self.started_at
        return None
    
    def start_job(self):
        """Mark job as started"""
        self.status = 'running'
        self.started_at = timezone.now()
        self.save(update_fields=['status', 'started_at'])
    
    def complete_job(self, success=True):
        """Mark job as completed or failed"""
        self.status = 'completed' if success else 'failed'
        self.finished_at = timezone.now()
        self.save(update_fields=['status', 'finished_at'])
    
    def add_log(self, level, message, timestamp=None):
        """Add a log entry to the job"""
        if timestamp is None:
            timestamp = timezone.now().isoformat()
        
        if 'entries' not in self.logs:
            self.logs['entries'] = []
        
        self.logs['entries'].append({
            'level': level,
            'message': message,
            'timestamp': timestamp
        })
        self.save(update_fields=['logs'])