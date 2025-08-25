from rest_framework.views import APIView
from rest_framework.response import Response

from .services import create_transactions_randomly

class UtilView(APIView):
    def post(self, _, ispb=None, quantity=None):
        create_transactions_randomly(ispb, quantity)

        return Response(status=204)
