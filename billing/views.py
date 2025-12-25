from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from orders.models import OrderItem
from .models import Bill

TAX_PERCENT = 5

class GenerateBill(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, table_id):
        items = OrderItem.objects.filter(order__table_id=table_id)

        total = sum(i.menu_item.price * i.quantity for i in items)
        tax = total * TAX_PERCENT / 100

        bill, _ = Bill.objects.update_or_create(
            table_id=table_id,
            defaults={
                'total_amount': total,
                'tax': tax,
                'status': 'PENDING'
            }
        )

        return Response({
            "bill_id": bill.id,
            "total": total,
            "tax": tax,
            "status": bill.status
        })


class MarkBillPaid(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, bill_id):
        bill = Bill.objects.get(id=bill_id)
        bill.status = 'PAID'
        bill.save()

        bill.table.status = 'AVAILABLE'
        bill.table.save()

        return Response({"message": "Payment successful"})
