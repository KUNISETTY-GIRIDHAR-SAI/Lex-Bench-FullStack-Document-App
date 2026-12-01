from django.urls import path
from .views import AuthRegisterView, AuthLoginView, DocumentListUploadView, DocumentDetailView

urlpatterns = [
    path('auth/register/', AuthRegisterView.as_view(), name='lex-register'),
    path('auth/login/', AuthLoginView.as_view(), name='lex-login'),
    path('documents/', DocumentListUploadView.as_view(), name='lex-doc-list'),
    path('documents/<int:doc_id>/', DocumentDetailView.as_view(), name='lex-doc-detail'),
]
