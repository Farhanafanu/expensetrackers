from django.shortcuts import render, redirect
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Expense
from .serializers import ExpenseSerializer

# ---------- API (List & Add) ----------
@api_view(['GET', 'POST'])
def expense_list(request):
    if request.method == 'GET':
        expenses = Expense.objects.all().order_by('-date')
        serializer = ExpenseSerializer(expenses, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = ExpenseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

# ---------- API (Update) ----------
@api_view(['PUT'])
def update_expense(request, id):
    try:
        expense = Expense.objects.get(id=id)
    except Expense.DoesNotExist:
        return Response({"error": "Expense not found"}, status=404)

    # request.data is used directly thanks to @api_view
    serializer = ExpenseSerializer(expense, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Updated successfully", "data": serializer.data}, status=200)
    
    return Response(serializer.errors, status=400)

# ---------- API (Delete) ----------
@api_view(['DELETE'])
def delete_expense(request, id):
    try:
        expense = Expense.objects.get(id=id)
        expense.delete()
        return Response({"message": "Deleted successfully"}, status=204)
    except Expense.DoesNotExist:
        return Response({"error": "Expense not found"}, status=404)

# ---------- UI PAGES ----------
def expense_page(request):
    return render(request, "expenses.html")

