from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

# Create your views here.
# READ (List view)
def home(request):
    students = Student.object.all()
    return render(request, 'core/home.html', {'students': students})

# CREATE
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            form = StudentForm()
            return render(request, 'core/add_student.html', {'form': form})
        
# UPDATE
def edit_student(request, pk):
    student = get_object_or_404(student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            form = StudentForm(instance=student)
            return render(request, 'core/edit_student.html', {'form': form})
        
# DELETE
def delete_student(request, pk):
    student = get_object_or_404(student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('home')
    return render(request, 'core/delete_student.html', {'student': student})