from django.db import models
from django.conf import settings


class Expense(models.Model):
    class Category(models.TextChoices):
        MAINTENANCE = 'MAINTENANCE', 'Maintenance'
        ELECTRICITY = 'ELECTRICITY', 'Electricity'
        WATER = 'WATER', 'Water'
        INTERNET = 'INTERNET', 'Internet'
        GROCERIES = 'GROCERIES', 'Groceries'
        SALARY = 'SALARY', 'Staff Salary'
        MISCELLANEOUS = 'MISC', 'Miscellaneous'

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=Category.choices)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    description = models.TextField(blank=True)
    receipt_image = models.ImageField(
        upload_to='expense_receipts/', null=True, blank=True
    )
    added_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL, null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.title} - ₹{self.amount} ({self.date})"