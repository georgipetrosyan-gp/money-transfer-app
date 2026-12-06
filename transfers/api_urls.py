from django.urls import path
from .api_views import SendView, TransferListView, WalletListView

urlpatterns = [
    path("wallets/", WalletListView.as_view(), name="api-wallets"),
    path("transfers/", TransferListView.as_view(), name="api-transfers"),
    path("send/", SendView.as_view(), name="api-send"),
]