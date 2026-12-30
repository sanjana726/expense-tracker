from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ExpenseForm
from .models import Expense

def dashboard(request):
    expenses = Expense.objects.all()
    month = request.GET.get("month", "")
    if month:
        try:
            year, month_number = map(int, month.split("-"))
            expenses = expenses.filter(date__year=year, date__month=month_number)
        except (ValueError, TypeError):
            month = ""
    total = expenses.aggregate(total=Sum("amount"))["total"] or 0
    category_totals = expenses.values("category").annotate(total=Sum("amount")).order_by("-total")
    return render(request, "expenses/dashboard.html", {
        "expenses": expenses, "total": total,
        "category_totals": category_totals, "selected_month": month,
    })

def add_expense(request):
    form = ExpenseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("dashboard")
    return render(request, "expenses/expense_form.html", {"form": form, "heading": "Add Expense"})

def edit_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    form = ExpenseForm(request.POST or None, instance=expense)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("dashboard")
    return render(request, "expenses/expense_form.html", {"form": form, "heading": "Edit Expense"})

def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == "POST":
        expense.delete()
        return redirect("dashboard")
    return render(request, "expenses/confirm_delete.html", {"expense": expense})
