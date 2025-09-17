from django.shortcuts import render, redirect
from .models import  Home

# Create your views here.
def homePage(request):
    all_students = Home.objects.all()
    context = {
             "attendance_list":all_students
    }
    return render(request,"home.html", context)


def addStudent(request):
    if request.method == 'POST':
        form_data = request.POST
        get_name = form_data.get("name")
        get_student_id = form_data.get("student_id")
        get_is_present = form_data.get("is_present")
        get_date = form_data.get("date")

        new_student = Home()
        new_student.name = get_name
        new_student.student_id = get_student_id
        new_student.is_present = get_is_present
        new_student.date = get_date
        new_student.save()

        return redirect("/")

    return render(request, "add.html")

def viewsingle_student(request, student_id):
    selected_student = Home.objects.get(id=student_id)
    context = {
        "selected":selected_student
    }
    return render(request,"view.html",context)
    
def editsingle_student(request, student_id):
    selected_student = Home.objects.get(id=student_id)
    if request.method == 'POST':
        form_data = request.POST
        get_name = form_data.get("name")
        get_student_id = form_data.get("student_id")
        get_is_present = form_data.get("is_present")
        get_date = form_data.get("date")

        edit_student = Home()
        edit_student.name = get_name
        edit_student.student_id = get_student_id
        edit_student.is_present = get_is_present
        edit_student.date = get_date
        edit_student.save()

        return redirect(f"/view/{student_id}/")

    context = {
        "selected":selected_student
    }
    return render(request,"edit.html",context)

