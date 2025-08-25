from rest_framework.views import APIView
from rest_framework.response import Response

class UtilView(APIView):
    def get(self, request, ispb=None, quantity=None):
        return Response({ 'ispb': ispb, 'quantity': quantity })
