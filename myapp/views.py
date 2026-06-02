from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import User, Teacher, Student
class RegisterView(View):
    def get(self, request):
        return render(request, 'register.html')
    def post(self, request):
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        role = request.POST.get('role')
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role,
            phone=phone
        )
        if role == 'teacher':
            qualification = request.POST.get('qualification')
            subject = request.POST.get('subject')
            experience = request.POST.get('experience')
            Teacher.objects.create(
                user=user,
                qualification=qualification,
                subject=subject,
                experience=experience
            )
        elif role == 'student':
            course = request.POST.get('course')
            roll_number = request.POST.get('roll_number')
            semester = request.POST.get('semester')
            Student.objects.create(
                user=user,

                course=course,

                roll_number=roll_number,

                semester=semester

            )

        messages.success(request, "Registration was successful. Please login.")

        return redirect('login')

class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')
    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(

            request,

            username=username,

            password=password

        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        messages.error(request, "Invalid username or password")

        return redirect('login')

class DashboardView(LoginRequiredMixin, View):

    login_url = 'login'

    def get(self, request):

        user = request.user

        if user.role == 'admin':

            return render(request, 'admin_dashboard.html')

        elif user.role == 'teacher':

            teacher = Teacher.objects.filter(user=user).first()

            return render(request, 'teacher_dashboard.html', {

                'teacher': teacher

            })

        elif user.role == 'student':

            student = Student.objects.filter(user=user).first()

            return render(request, 'student_dashboard.html', {

                'student': student

            })

        return redirect('login')

class LogoutView(View):

    def get(self, request):

        logout(request)

        return redirect('login')
 