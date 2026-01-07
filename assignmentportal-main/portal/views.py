from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .models import Assignment, Task
from .forms import SignupForm, LoginForm

def home(request):
    return render(request, 'portal/home.html')

# ----- AUTH VIEWS -----

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            if user.profile.role == 'Teacher':
                return redirect('teacher_dashboard')
            else:
                return redirect('student_dashboard')
    else:
        form = SignupForm()
    return render(request, 'portal/signup.html', {'form': form})

def login_view(request):
    msg = None
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                if hasattr(user, 'profile'):
                    if user.profile.role == 'Teacher':
                        return redirect('teacher_dashboard')
                    else:
                        return redirect('student_dashboard')
                else:
                    return redirect('home') # No profile? fallback
            else:
                msg = 'Invalid credentials'
    else:
        form = LoginForm()
    return render(request, 'portal/login.html', {'form': form, 'msg': msg})

def logout_view(request):
    logout(request)
    return redirect('home')


# ----- STUDENT VIEWS -----

@login_required
def student_dashboard(request):
    if not hasattr(request.user, 'profile') or request.user.profile.role != 'Student':
        return redirect('teacher_dashboard')
    # filter by user's domain
    domain = request.user.profile.domain
    tasks = Task.objects.filter(domain=domain).order_by('-created_at')
    return render(request, 'portal/student_dashboard.html', {
        'tasks': tasks,
        'domain': domain
    })

@login_required
def submit_assignment(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        Assignment.objects.create(
            task=task,
            student=request.user, # Linked to User
            student_name=request.user.username, # Legacy/Display
            file=request.FILES['file'],
            domain=task.domain,
            title=task.title,
            due_date=task.due_date
        )
        return render(request, 'portal/submit.html', {'msg': 'Assignment Submitted', 'task': task})
    return render(request, 'portal/submit.html', {'task': task})


# ----- TEACHER VIEWS -----

@login_required
def teacher_dashboard(request):
    if not hasattr(request.user, 'profile') or request.user.profile.role != 'Teacher':
        return redirect('student_dashboard')
    domain = request.user.profile.domain
    tasks = Task.objects.filter(domain=domain).order_by('-created_at')
    # Filter assignments by domain
    assignments = Assignment.objects.filter(domain=domain).order_by('-submitted_at')
    
    return render(request, 'portal/teacher_dashboard.html', {
        'assignments': assignments,
        'tasks': tasks,
        'domain': domain
    })

@login_required
def create_task(request):
    if request.method == 'POST':
        Task.objects.create(
            created_by=request.user,
            title=request.POST['title'],
            description=request.POST['description'],
            domain=request.user.profile.domain,
            due_date=request.POST['due_date'] if request.POST['due_date'] else None
        )
        return redirect('teacher_dashboard')
    return redirect('teacher_dashboard')

@login_required
def update_assignment(request, id):
    if request.method == 'POST':
        assignment = Assignment.objects.get(id=id)
        if 'grade' in request.POST:
            assignment.grade = request.POST['grade']
        if 'review' in request.POST:
            assignment.review = request.POST['review']
        assignment.save()
        return redirect('teacher_dashboard')
    return redirect('teacher_dashboard')