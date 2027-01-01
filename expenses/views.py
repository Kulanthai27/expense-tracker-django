from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from .models import Expense
from .forms import ExpenseForm
from django.db.models.functions import TruncMonth
import csv
from django.http import HttpResponse


@login_required
def expense_list(request):
    user_expenses = Expense.objects.filter(user=request.user)
    expenses = user_expenses

    category = request.GET.get('category', '')
    if category:
        expenses = expenses.filter(category=category)

    total = expenses.aggregate(total=Sum('amount'))['total'] or 0

    # Chart data (ella expenses um)
    cat_rows = (user_expenses.values('category')
                .annotate(total=Sum('amount')).order_by('-total'))
    category_chart = {
        'labels': [r['category'] for r in cat_rows],
        'values': [float(r['total']) for r in cat_rows],
    }

    month_rows = (user_expenses.annotate(month=TruncMonth('date'))
                  .values('month').annotate(total=Sum('amount')).order_by('month'))
    monthly_chart = {
        'labels': [r['month'].strftime('%b %Y') for r in month_rows],
        'values': [float(r['total']) for r in month_rows],
    }

    context = {
        'expenses': expenses,
        'total': total,
        'category': category,
        'category_choices': Expense.CATEGORY_CHOICES,
        'category_chart': category_chart,
        'monthly_chart': monthly_chart,
    }
    return render(request, 'expenses/expense_list.html', context)


@login_required
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm()
    return render(request, 'expenses/expense_form.html', {'form': form, 'heading': 'Add Expense'})


@login_required
def edit_expense(request, id):
    expense = get_object_or_404(Expense, id=id, user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'expenses/expense_form.html', {'form': form, 'heading': 'Edit Expense'})


@login_required
def delete_expense(request, id):
    expense = get_object_or_404(Expense, id=id, user=request.user)
    if request.method == 'POST':
        expense.delete()
    return redirect('expense_list')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('expense_list')
    else:
        form = UserCreationForm()
    return render(request, 'expenses/signup.html', {'form': form})

@login_required
def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="expenses.csv"'

    writer = csv.writer(response)
    writer.writerow(['Date', 'Title', 'Category', 'Amount', 'Notes'])
    for e in Expense.objects.filter(user=request.user):
        writer.writerow([e.date, e.title, e.category, e.amount, e.notes])

    return response