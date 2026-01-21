from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Student, Subject, Book
from .serializers import BookSerializer
from rest_framework import viewsets, serializers

# -------------------------------
# 0️⃣ API: Book
# -------------------------------
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


# -------------------------------
# 1️⃣ REGISTER
# -------------------------------
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        birth_year = request.POST.get('birth_year')
        school = request.POST.get('school')
        grade = request.POST.get('grade')
        password = request.POST.get('password')

        student_id = request.session.get('student_id')
        if student_id:
            return redirect('payment')

        if Student.objects.filter(username=username).exists():
            return HttpResponse("Ката: мындай колдонуучу буга чейин бар!")

        student = Student.objects.create(
            username=username,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            birth_year=birth_year,
            school=school,
            grade=grade,
            password=password,
            paid=False,
            score=0
        )

        request.session['student_id'] = student.id
        return redirect('payment')

    return render(request, 'testapp/register.html')


# -------------------------------
# 2️⃣ PAYMENT (ДЕМО БАНК)
# -------------------------------
def payment(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('register')

    student = Student.objects.filter(id=student_id).first()
    if not student:
        return redirect('register')

    if request.method == 'POST':
        student.paid = True
        student.save()
        return redirect('subjects')

    return render(request, 'testapp/payment.html', {
        'student': student,
        'balance': 12500,
        'amount': 5000
    })


# -------------------------------
# 3️⃣ SUBJECTS
# -------------------------------
def subjects(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('register')

    student = Student.objects.filter(id=student_id).first()
    if not student:
        return redirect('register')

    subject_names = [
        "Кыргыз тили",
        "Кыргыз адабияты",
        "Алгебра",
        "Геометрия",
        "Орус тили",
        "Орус адабияты",
        "История",
        "Англис тили",
    ]

    for name in subject_names:
        Subject.objects.get_or_create(name=name)

    subjects = Subject.objects.all()

    if request.method == 'POST':
        selected = request.POST.getlist('selected_subjects')
        if len(selected) != 4:
            return render(request, 'testapp/subjects.html', {
                'student': student,
                'subjects': subjects,
                'error': 'Так 4 предмет тандашыңыз керек!'
            })

        request.session['selected_subjects'] = selected
        return redirect('test', subject_id=selected[0])

    return render(request, 'testapp/subjects.html', {
        'student': student,
        'subjects': subjects
    })


# -------------------------------
# 4️⃣ TEST
# -------------------------------
def test(request, subject_id):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('register')

    student = Student.objects.filter(id=student_id).first()
    if not student:
        return redirect('register')

    if request.method == 'POST':
        try:
            score = int(request.POST.get('score', 0))
        except ValueError:
            score = 0

        student.score += score
        student.save()

        selected_subjects = request.session.get('selected_subjects', [])
        if subject_id in selected_subjects:
            index = selected_subjects.index(subject_id)
            if index + 1 < len(selected_subjects):
                next_subject = selected_subjects[index + 1]
                return redirect('test', subject_id=next_subject)

        return redirect('result')

    return render(request, 'testapp/test.html', {
        'student': student,
        'subject_id': subject_id
    })


# -------------------------------
# 5️⃣ RESULT
# -------------------------------
def result(request):
    student_id = request.session.get('student_id')
    student = Student.objects.filter(id=student_id).first() if student_id else None

    return render(request, 'testapp/result.html', {
        'student': student
    })


# -------------------------------
# 6️⃣ API: Student (кошумча)
# -------------------------------
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
