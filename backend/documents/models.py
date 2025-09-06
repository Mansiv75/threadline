from django.db import models
from django.utils import timezone
from organizations.models import Organization, User


class Document(models.Model):
    """Document model for storing document metadata"""
    title = models.CharField(max_length=500)
    source_url = models.URLField(blank=True, null=True)
    hash = models.CharField(max_length=64, unique=True)  # SHA-256 hash
    uploaded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='documents'
    )
    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='uploaded_documents'
    )
    file_size = models.BigIntegerField(null=True, blank=True)
    mime_type = models.CharField(max_length=100, blank=True)
    is_processed = models.BooleanField(default=False)
    processing_error = models.TextField(blank=True)
    
    class Meta:
        db_table = 'documents'
        ordering = ['-uploaded_at']
        indexes = [
            models.Index(fields=['organization', 'uploaded_at']),
            models.Index(fields=['hash']),
            models.Index(fields=['is_processed']),
        ]
    
    def __str__(self):
        return self.title


class DocumentChunk(models.Model):
    """Document chunk model for storing text chunks of documents"""
    document = models.ForeignKey(
        Document,
        on_delete=models.CASCADE,
        related_name='chunks'
    )
    text = models.TextField()
    order = models.PositiveIntegerField()
    start_char = models.PositiveIntegerField(null=True, blank=True)
    end_char = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'document_chunks'
        unique_together = ['document', 'order']
        ordering = ['document', 'order']
        indexes = [
            models.Index(fields=['document', 'order']),
        ]
    
    def __str__(self):
        return f"{self.document.title} - Chunk {self.order}"