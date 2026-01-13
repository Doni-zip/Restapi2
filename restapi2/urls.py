from django.contrib import admin
from django.urls import path
from core.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('company/', CompanyAPIView.as_view(), name="company_endpoint"),
    path('color/', ColorAPIView.as_view(), name="color_endpoint"),
    path('smartphone/', SmartphoneAPIView.as_view(), name="smartphone_endpoint"),
]
