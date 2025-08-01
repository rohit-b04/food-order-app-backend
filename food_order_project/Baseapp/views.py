import os.path
from operator import is_not
from pydoc import safeimport
from django.http import JsonResponse
from django.shortcuts import render
from pyexpat.errors import messages
from rest_framework.decorators import api_view
from rest_framework.response import Response
#from .serializers import TaskSerializer
import json
import random


@api_view(['GET'])
def availableMeals(request):
     #print('endpointhit')
     base_dir = os.path.dirname(__file__)
     file_path = os.path.join(base_dir, 'DataFiles', 'available-meals.json')
     try:
          with open(file_path, 'r') as f:
               data = json.load(f)
               tempData = data
               for d in tempData:
                    d['image'] = 'static/' + d['image']
                    #print(d['image'])
               return Response(tempData)
     except Exception as e:
          return Response({'message': f'{e}'})


@api_view(['POST'])
def orders(request):
     #print(request.data)
     orderDetails = request.data['order']
     if(not orderDetails or not
     orderDetails['items']):
          #print('incomplete data')
          return Response({'message': 'missing data'})

     id = (random.random()) * 1000
     updatedData = {**orderDetails, "id": f'{id}'}
     #print(updatedData)
     base_dir = os.path.dirname(__file__)
     file_path = os.path.join(base_dir, 'DataFiles', 'orders.json')
     try:
          with open(file_path, 'r') as file:
               all_orders = json.load(file)
     except Exception as e:
          
          all_orders = []

     all_orders.append(updatedData)

     with open(file_path, 'w') as file:
          json.dump(all_orders, file, indent=4)

     return Response({'message': 'success'})