from rest_framework.views import APIView, Response
from .models import *
from .serializer import *

class CompanyAPIView(APIView):
    def get(self, request):
        companies = Company.objects.all()
        serializer = CompanySerializer(companies, many=True)

        return Response(serializer.data)
    
class ColorAPIView(APIView):
    def get(self, request):
        colors = Color.objects.all()
        serializer = ColorSerializer(colors, many=True)

        return Response(serializer.data)
    
class SmartphoneAPIView(APIView):
    def get(self, request):
        smartphones = Smartphone.objects.all()
        serializer = SmartphoneSerializer(smartphones, many=True)

        return Response(serializer.data)

