from django.urls import path
from .views import GenerateBill, MarkBillPaid

urlpatterns = [
    path('generate/<int:table_id>/', GenerateBill.as_view()),
    path('paid/<int:bill_id>/', MarkBillPaid.as_view()),
]
