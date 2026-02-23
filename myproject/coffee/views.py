from django.shortcuts import render # เพิ่มบรรทัดนี้เพื่อดึงหน้า HTML
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import CustomerProfile

# --- ส่วนของ API สำหรับสะสมแต้ม ---
class BuyCoffeeView(APIView):
    def post(self, request):
        # ดึง Profile ของคนที่ Login อยู่ (ถ้าไม่มีให้สร้างใหม่)
        profile, created = CustomerProfile.objects.get_or_create(user=request.user)
        
        profile.points += 1
        discount = 0
        message = f"สะสมแต้มสำเร็จ! ตอนนี้มี {profile.points} แต้ม"

        if profile.points == 8:
            discount = 100
            message = "เย้! ครบ 8 แต้ม รับฟรี 100% (แต้มรีเซ็ตเป็น 0 แล้ว)"
            profile.points = 0 
        elif profile.points == 4:
            discount = 50
            message = "ยินดีด้วย! ครบ 4 แต้ม รับส่วนลด 50%"

        profile.save()
        return Response({
            "message": message,
            "current_points": profile.points,
            "discount_percent": discount
        })

from django.shortcuts import render

def index_view(request):
    return render(request, 'index.html')