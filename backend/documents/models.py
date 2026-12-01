from django.db import models
from django.contrib.auth.models import User


class DocumentRecord(models.Model):
    STATUS_CHOICES = [
        ('QUEUED', 'Queued'),
        ('PROCESSING', 'Processing'),
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='documents')
    title = models.CharField(max_length=255, db_index=True)
    file_name = models.CharField(max_length=255, blank=True, default='')
    file_size_bytes = models.PositiveIntegerField(default=0)
    raw_content = models.TextField()
    document_type = models.CharField(max_length=100, default='General Agreement', db_index=True)
    risk_tier = models.CharField(max_length=20, default='LOW')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='QUEUED', db_index=True)
    summary_text = models.TextField(blank=True, default='')
    key_clauses = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['owner', 'status'], name='idx_doc_owner_status'),
        ]

    def __str__(self):
        return f"{self.title} [{self.status}]"


class AnalysisLog(models.Model):
    document = models.ForeignKey(DocumentRecord, on_delete=models.CASCADE, related_name='logs')
    action = models.CharField(max_length=100)
    processing_ms = models.PositiveIntegerField(default=0)
    details = models.TextField(blank=True, default='')
    logged_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-logged_at']
