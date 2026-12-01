from rest_framework import serializers
from .models import DocumentRecord, AnalysisLog


class AnalysisLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisLog
        fields = ['id', 'action', 'processing_ms', 'details', 'logged_at']


class DocumentRecordSerializer(serializers.ModelSerializer):
    logs = AnalysisLogSerializer(many=True, read_only=True)
    owner_username = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = DocumentRecord
        fields = [
            'id', 'owner_username', 'title', 'file_name', 'file_size_bytes',
            'raw_content', 'document_type', 'risk_tier', 'status',
            'summary_text', 'key_clauses', 'logs', 'created_at', 'updated_at',
        ]
        read_only_fields = ['document_type', 'risk_tier', 'status', 'summary_text', 'key_clauses']
