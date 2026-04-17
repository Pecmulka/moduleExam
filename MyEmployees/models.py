from django.db import models
from datetime import date
import calendar

class City (models.Model):
    name = models.CharField(max_length=100)

class Street (models.Model):
    name = models.CharField(max_length=100)

class Address (models.Model):
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    index = models.IntegerField(null=True, blank=True)
    street = models.ForeignKey(Street, on_delete=models.CASCADE)
    house = models.IntegerField(null=True, blank=True)
    appartment = models.IntegerField(null=True, blank=True)
    office = models.IntegerField(null=True, blank=True)

class Company (models.Model):
    company_name = models.CharField(max_length=100)
    inn = models.CharField(max_length=11)
    legal_address = models.ForeignKey(Address, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)

class Position (models.Model):
    name = models.CharField(max_length=100)

class Employee (models.Model):
    employee_fio = models.CharField(max_length=100)
    passport_series = models.CharField(max_length=4)
    passport_number = models.CharField(max_length=6)
    address = models.ForeignKey(Address, on_delete=models.CASCADE)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    position = models.ForeignKey(Position, on_delete=models.CASCADE)
    start_date = models.DateField()

    @property
    def work_duration(self):
        """Возвращает стаж в формате: X г. Y мес. Z дн."""
        if not self.start_date:
            return "—"

        today = date.today()
        if self.start_date > today:
            return "Не начала работу"

        years = today.year - self.start_date.year
        months = today.month - self.start_date.month
        days = today.day - self.start_date.day

        # Корректировка отрицательных дней
        if days < 0:
            months -= 1
            prev_month = today.month - 1 if today.month > 1 else 12
            prev_year = today.year if today.month > 1 else today.year - 1
            days += calendar.monthrange(prev_year, prev_month)[1]

        # Корректировка отрицательных месяцев
        if months < 0:
            years -= 1
            months += 12

        parts = []
        if years: parts.append(f"{years} г.")
        if months: parts.append(f"{months} мес.")
        parts.append(f"{days} дн.")

        return " ".join(parts)
