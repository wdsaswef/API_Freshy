from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import CustomerProfile
from .serializers import BuyCoffeeSerializer


class BuyCoffeeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = BuyCoffeeSerializer(data=request.data)
        
        # ✅ validate input
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        user = request.user

        # ✅ ดึง profile ของ user จริง
        profile, _ = CustomerProfile.objects.get_or_create(user=user)

        # ✅ เพิ่มแต้ม
        profile.points += 1
        discount = 0
        message = f"สะสมแต้มสำเร็จ! ตอนนี้มี {profile.points} แต้ม"

        # ✅ logic ส่วนลด
        if profile.points == 8:
            discount = 100
            message = "เย้! ครบ 8 แต้ม รับฟรี 100% (แต้มรีเซ็ตแล้ว)"
            profile.points = 0
        elif profile.points == 4:
            discount = 50
            message = "ยินดีด้วย! ครบ 4 แต้ม รับส่วนลด 50%"

        profile.save()

        return Response({
            "message": message,
            "current_points": profile.points,
            "discount_percent": discount,
            "user": user.username
        }, status=status.HTTP_200_OK)


def index_view(request):
    return render(request, 'index.html')
