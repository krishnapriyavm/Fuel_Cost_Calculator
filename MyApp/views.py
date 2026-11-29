from django.shortcuts import render
from django.views.generic import View
import json
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

# Create your views here.

@method_decorator(csrf_exempt, name='dispatch')
class FuelCostView(View):
    def post(self, request):
        data = json.loads(request.body)
        distance = data.get("distance")
        mileage = data.get("mileage")
        fuel_price = data.get("fuel_price")
        fuel_required = distance / mileage
        total_cost = fuel_required * fuel_price
        result = {
            "distance" : distance,
            "mileage" : mileage,
            "fuel_price" : fuel_price,
            "fuel_required" : fuel_required,
            "total_cost" : total_cost
        }
        return JsonResponse(result)