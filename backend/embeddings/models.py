from django.db import models
from django.contrib.postgres.fields import ArrayField
from documents.models import DocumentChunk


class Embedding(models.Model):
    """Embedding model for storing vector embeddings of document chunks"""
    chunk = models.OneToOneField(
        DocumentChunk,
        on_delete=models.CASCADE,
        related_name='embedding'
    )
    vector = ArrayField(
        models.FloatField(),
        size=None,  # Variable size for different embedding models
        help_text="Vector embedding of the chunk text"
    )
    model_name = models.CharField(
        max_length=100,
        help_text="Name of the embedding model used (e.g., 'text-embedding-ada-002')"
    )
    model_version = models.CharField(max_length=50, blank=True)
    dimension = models.PositiveIntegerField(
        help_text="Dimension of the embedding vector"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'embeddings'
        indexes = [
            models.Index(fields=['model_name']),
            models.Index(fields=['created_at']),
            models.Index(fields=['dimension']),
        ]
    
    def __str__(self):
        return f"Embedding for {self.chunk} (dim: {self.dimension})"
    
    def save(self, *args, **kwargs):
        # Automatically set dimension from vector length
        if self.vector and not self.dimension:
            self.dimension = len(self.vector)
        super().save(*args, **kwargs)