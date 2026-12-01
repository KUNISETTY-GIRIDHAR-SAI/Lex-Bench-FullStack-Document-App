import time
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework import status, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from .models import DocumentRecord, AnalysisLog
from .serializers import DocumentRecordSerializer
from .analyzer import analyze_document_content


class AuthRegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        username = request.data.get('username', '').strip()
        password = request.data.get('password', '')
        email = request.data.get('email', '').strip()
        if len(username) < 3 or len(password) < 6:
            return Response({'detail': 'Username (>=3 chars) and password (>=6 chars) required.'}, status=status.HTTP_400_BAD_REQUEST)
        if User.objects.filter(username=username).exists():
            return Response({'detail': 'Username already exists.'}, status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.create_user(username=username, email=email, password=password)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({'token': token.key, 'username': user.username}, status=status.HTTP_201_CREATED)


class AuthLoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        user = authenticate(username=request.data.get('username', ''), password=request.data.get('password', ''))
        if not user:
            return Response({'detail': 'Invalid credentials.'}, status=status.HTTP_401_UNAUTHORIZED)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({'token': token.key, 'username': user.username})


class DocumentListUploadView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        docs = DocumentRecord.objects.filter(owner=request.user).prefetch_related('logs')
        search = request.query_params.get('search', '').strip()
        status_filter = request.query_params.get('status', '').strip()
        if search:
            docs = docs.filter(Q(title__icontains=search) | Q(document_type__icontains=search) | Q(summary_text__icontains=search))
        if status_filter:
            docs = docs.filter(status=status_filter)
        return Response(DocumentRecordSerializer(docs, many=True).data)

    def post(self, request):
        start = time.perf_counter()
        title = request.data.get('title', '').strip()
        raw_content = request.data.get('raw_content', '').strip()
        file_name = ''
        file_size = 0

        if 'file' in request.FILES:
            uploaded = request.FILES['file']
            file_name = uploaded.name
            file_size = uploaded.size
            raw_content = uploaded.read().decode('utf-8', errors='ignore')
            if not title:
                title = file_name

        if not title or not raw_content:
            return Response({'detail': 'Title and document content or file are required.'}, status=status.HTTP_400_BAD_REQUEST)

        if not file_size:
            file_size = len(raw_content.encode('utf-8'))

        doc = DocumentRecord.objects.create(
            owner=request.user,
            title=title,
            file_name=file_name or f"{title.lower().replace(' ', '_')}.txt",
            file_size_bytes=file_size,
            raw_content=raw_content,
            status='PROCESSING',
        )

        result = analyze_document_content(raw_content)
        doc.document_type = result['document_type']
        doc.risk_tier = result['risk_tier']
        doc.summary_text = result['summary_text']
        doc.key_clauses = result['key_clauses']
        doc.status = 'COMPLETED'
        doc.save()

        elapsed_ms = max(1, int((time.perf_counter() - start) * 1000))
        AnalysisLog.objects.create(
            document=doc,
            action='AUTOMATED_DOCUMENT_ANALYSIS',
            processing_ms=elapsed_ms,
            details=f"Classified as {doc.document_type} with {doc.risk_tier} risk.",
        )

        return Response(DocumentRecordSerializer(doc).data, status=status.HTTP_201_CREATED)


class DocumentDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, doc_id):
        doc = get_object_or_404(DocumentRecord, id=doc_id, owner=request.user)
        return Response(DocumentRecordSerializer(doc).data)

    def delete(self, request, doc_id):
        doc = get_object_or_404(DocumentRecord, id=doc_id, owner=request.user)
        doc.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
