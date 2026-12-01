from rest_framework.test import APIClient
from rest_framework import status
from django.test import TestCase


class LexBenchFullStackAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_auth_upload_search_and_delete_document(self):
        reg = self.client.post('/api/auth/register/', {
            'username': 'counsel1',
            'email': 'counsel@lexbench.io',
            'password': 'SecurePassword123',
        }, format='json')
        self.assertEqual(reg.status_code, status.HTTP_201_CREATED)
        token = reg.data['token']
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token}')

        upload = self.client.post('/api/documents/', {
            'title': 'Vendor Mutual NDA',
            'raw_content': 'This Mutual Non-Disclosure Agreement covers confidential data. Either party may terminate on 30 days notice. Liability is limited to fees paid.',
        }, format='json')
        self.assertEqual(upload.status_code, status.HTTP_201_CREATED)
        self.assertEqual(upload.data['status'], 'COMPLETED')
        self.assertEqual(upload.data['risk_tier'], 'LOW')
        self.assertGreaterEqual(len(upload.data['logs']), 1)

        search = self.client.get('/api/documents/?search=Vendor')
        self.assertEqual(search.status_code, status.HTTP_200_OK)
        self.assertEqual(len(search.data), 1)

        doc_id = upload.data['id']
        delete_res = self.client.delete(f'/api/documents/{doc_id}/')
        self.assertEqual(delete_res.status_code, status.HTTP_204_NO_CONTENT)
