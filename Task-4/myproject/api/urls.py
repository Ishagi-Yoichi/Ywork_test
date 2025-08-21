from django.urls import path
from .import views

urlpatterns = [
    path('department/create/', views.department_create, name='department-create'),
    path('employee/create/', views.employee_create, name='employee-create'),
    path('employee/<int:pk>/salary/', views.employee_salary, name='employee-salary'),
    path('leave/increase/', views.leave_increase, name='leave-increase'),
    path('payable/salary/', views.payable_salary, name='payable-salary'),
    path('employee/<int:pk>/salary/', views.employee_salary, name='employee-salary'),
    path('high-earners/month/', views.high_earners_month, name='high-earners-month'),
    path('leave/create',views.create_leave, name='leave-create'),

]
