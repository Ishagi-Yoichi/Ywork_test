from django.shortcuts import render
from httpx import request
from .models import department , employee ,leaveApplication
from .serialiser import DpSerializers, EmpSerializers, LeaveSerializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status , serializers
from django.db.models import Max
# Create your views here.

@api_view(['POST'])
def department_create(request):
    serializer = DpSerializers(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def employee_create(request):
    serializer = EmpSerializers(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST','PUT'])
def employee_salary(request,self,pk):
    try:
        #getting employee with primary key
        employee = employee.objects.get(pk=pk)
    except employee.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PUT':
        serializer = EmpSerializers(employee, data=request.data)
        if serializer.is_valid():
            #updated salary 
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_leave(request):
    serializer = LeaveSerializers(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT', 'POST'])
def leave_increase(request):
    leaveApplication.objects.create(employee_id=1, month=8, year=2025, leave_count=0)

    employee_id = request.data.get('employee_id')
    month = request.data.get('month')
    year = request.data.get('year')

    try:
        leave = leaveApplication.objects.get(employee_id=employee_id, month=month, year=year)
    except leaveApplication.DoesNotExist:
        return Response({'error': 'Leave record not found.'}, status=status.HTTP_404_NOT_FOUND)

    leave.leave_count += 1
    leave.save()

    serializer = LeaveSerializers(leave)
    return Response(serializer.data)

@api_view(['POST'])
def payable_salary(request):
    serializer = EmpSerializers(data=request.data)
    if serializer.is_valid():
        employee = serializer.save()
        base_salary = employee.salary
        no_of_leaves = employee.leave_count
        payable = base_salary - (no_of_leaves * (base_salary / 25))
        return Response({"message": "payable salary is:", "payable": payable}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def high_earners(request):
    max_salary = employee.objects.aggregate(Max('salary'))['salary__max']
    if max_salary is None:
        return Response([], status=status.HTTP_200_OK)
    top_earners = employee.objects.filter(salary=max_salary)
    serializer = EmpSerializers(top_earners, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET'])
def high_earners_month(request):
    month = request.query_params.get('month')
    year = request.query_params.get('year')

    if not month or not year:
        return Response({'error': 'Month and year are required.'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        month = int(month)
        year = int(year)
    except ValueError:
        return Response({'error': 'Invalid month or year.'}, status=status.HTTP_400_BAD_REQUEST)

    high_earners = leaveApplication.objects.filter(month=month, year=year).order_by('-employee__salary')
    serializer = LeaveSerializers(high_earners, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)