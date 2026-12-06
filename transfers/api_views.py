from django.db.models import Q
from rest_framework import generics, serializers
from .models import Transfer, Wallet
from .serializers import TransferSerializer, WalletSerializer, SendSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from src.wallets import send_money


class WalletListView(generics.ListAPIView):
    serializer_class = WalletSerializer

    def get_queryset(self):
        return Wallet.objects.filter(user=self.request.user)


class TransferListView(generics.ListAPIView):
    serializer_class = TransferSerializer

    def get_queryset(self):
        return Transfer.objects.filter(
            Q(user=self.request.user) | Q(recipient=self.request.user)
        ).order_by("-created_at")

class SendView(APIView):
    def post(self, request):
        serializer = SendSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data
        try:
            transfer = send_money(
                request.user,
                data["recipient"],
                data["currency"],
                data["amount"],
            )
        except ValueError as e:
            return Response({"error": str(e)}, status=400)

        return Response(TransferSerializer(transfer).data, status=201)
