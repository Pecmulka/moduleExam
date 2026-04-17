from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .models import City, Street, Address, Company, Employee, Position

def login_view(request):
    try:
        if request.method == 'POST':
            user = authenticate(request,
                                username=request.POST.get('username'),
                                password=request.POST.get('password'))
            if user:
                login(request, user)
                messages.success(request, 'Вы вошли в аккаунт')
                return redirect('list')
            return render(request, 'login.html', {'err': 'Неверный логин или пароль'})
        return render(request, 'login.html')
    except Exception as e:
        messages.error(request, str(e))
        return redirect('login')

def logout_view(request):
    logout(request)
    messages.success(request, 'Успешно вышли из аккаунта')
    return redirect('list')

def employee_list(request):
    try:
        employees = Employee.objects.all()
        positions = Position.objects.all()
        search = request.GET.get('search')
        if search:
            employees = employees.filter(employee_fio__icontains=search)

        filter = request.GET.get('filter')
        if filter:
            employees = employees.filter(position_id=filter)

        return render(request, 'index.html', {
            'employees': employees,
            'search': search,
            'filter': filter,
            'positions': positions,
        })
    except Exception as e:
        messages.error(request, str(e))
        return render(request, 'index.html', {
            'employees': [],
            'search': '',
            'filter': '',
            'positions': [],
        })

@login_required
def employee_edit(request, pk):
    try:
        employees = get_object_or_404(Employee, pk=pk)
        positions = Position.objects.all()
        companies = Company.objects.all()
        address = Address.objects.all()
        cities = City.objects.all()
        streets = Street.objects.all()
        if request.method == 'POST':
            employees.name = request.POST.get('name')
            employees.passport_series = request.POST.get('series')
            employees.passport_number = request.POST.get('number')
            employees.address.city_id = request.POST.get('city')
            employees.address.street_id = request.POST.get('street')
            employees.address.house_number = request.POST.get('house_number')
            employees.address.appartment = request.POST.get('appartment')
            employees.position_id = request.POST.get('position')
            employees.start_date = request.POST.get('start_date')
            employees.save()
            messages.success(request, 'Успешно изменено')
            return redirect('list')
        return render(request, 'edit.html', {
            'employees': employees,
            'positions': positions,
            'companies': companies,
            'address': address,
            'cities': cities,
            'streets': streets,
        })
    except Exception as e:
        messages.error(request, str(e))
        return redirect('list')

@login_required
def employee_delete(request, pk):
    try:
        Employee.objects.filter(pk=pk).delete()
        messages.success(request, 'Сотрудник удален')
    except Exception as e:
        messages.error(request, str(e))
    return redirect('list')

