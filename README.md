# Ex 03 - CRUD Web Application Development Using Django

## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## DESIGN STEPS

**Step 1:** Create a Django project (`StudentProject`) and an application (`students`).

**Step 2:** Define the `Student` model with the required fields (`name`, `register_number`, `department`, `email`).

**Step 3:** Run migrations (`makemigrations` and `migrate`) to create the database table.

**Step 4:** Configure URL routing in `StudentProject/urls.py` for Home (`student_list`), Add (`add_student`), Update (`update_student`), and Delete (`delete_student`) operations.

**Step 5:** Create the `student_list()` view to retrieve and display all student records.

**Step 6:** Create the `add_student()` view to insert a new student record into the database.

**Step 7:** Create the `update_student()` view to modify an existing student record using its ID.

**Step 8:** Create the `delete_student()` view to remove a student record using its ID.

**Step 9:** Design the HTML templates (`student_list.html`, `add_student.html`, `update_student.html`, `delete_student.html`) for Read, Create, Update, and Delete operations.

**Step 10:** Run the Django development server and perform all CRUD operations through the web browser.

## PROJECT STRUCTURE

```text
FWAD-EX-03/
├── StudentProject/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── students/
│   ├── migrations/
│   ├── templates/
│   │   ├── student_list.html
│   │   ├── add_student.html
│   │   ├── update_student.html
│   │   └── delete_student.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── output/
│   ├── read_students.png
│   ├── create_student.png
│   ├── update_student.png
│   └── delete_student.png
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

## HOW TO RUN

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py test
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser to view, search, add, update, and delete student records.

## PROGRAM

### `students/models.py`
```python
from django.db import models


class Student(models.Model):
    """Represents a student record managed via Django CRUD operations."""

    name = models.CharField(max_length=100)
    register_number = models.IntegerField(unique=True)
    department = models.CharField(max_length=50)
    email = models.EmailField()

    class Meta:
        ordering = ["register_number"]

    def __str__(self):
        return f"{self.name} ({self.register_number})"
```

### `students/forms.py`
```python
from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "register_number", "department", "email"]
```

### `students/views.py`
```python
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
```

### `StudentProject/urls.py`
```python
from django.contrib import admin
from django.urls import path
from students import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.student_list, name='student_list'),
    path('add/', views.add_student, name='add_student'),
    path('update/<int:id>/', views.update_student, name='update_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
]
```

## OUTPUT

### 1. Read (Student Records List)
![Read Student Records](output/read_students.png)

### 2. Create (Add Student)
![Create Student](output/create_student.png)

### 3. Update (Modify Student)
![Update Student](output/update_student.png)

### 4. Delete (Remove Student)
![Delete Student](output/delete_student.png)

## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.
