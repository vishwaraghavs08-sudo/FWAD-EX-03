from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


def student_list(request):
    """Read and display all student records (with optional search)."""
    query = request.GET.get("q", "").strip()
    students = Student.objects.all()
    if query:
        students = students.filter(
            Q(name__icontains=query)
            | Q(register_number__icontains=query)
            | Q(department__icontains=query)
            | Q(email__icontains=query)
        )
    return render(request, "student_list.html", {"students": students, "query": query})


def add_student(request):
    """Create a new student record."""
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Added student {student.name} (Reg. No. {student.register_number}).")
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "add_student.html", {"form": form})


def update_student(request, id):
    """Update an existing student record by primary key."""
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Updated student {student.name} (Reg. No. {student.register_number}).")
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)
    return render(request, "update_student.html", {"form": form, "student": student})


def delete_student(request, id):
    """Delete an existing student record after confirmation."""
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        name = student.name
        student.delete()
        messages.success(request, f"Deleted student {name}.")
        return redirect("student_list")
    return render(request, "delete_student.html", {"student": student})
