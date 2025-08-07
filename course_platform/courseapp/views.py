from django.shortcuts import render
from courseapp.models import Course, Teacher

def course_detail(request):
    course = Course.objects.get(title="Python Basics")
    teacher = Teacher.objects.get(name="Dr. Smith")
    lessons = course.lessons.all()
    courses_by_teacher = teacher.courses.all()

    return render(request, 'courseapp/course_detail.html', {
        'course': course,
        'lessons': lessons,
        'teacher': teacher,
        'courses_by_teacher': courses_by_teacher,
    })


# from django.shortcuts import render

# def list_courses(request):  # <-- The function is named 'list_courses'
#     # ... your code ...
#     return render(request, 'course_list.html', {})

from django.shortcuts import render
from .models import Course  # Assuming you have a Course model

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses})