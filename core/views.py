from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Attendee, Speaker, Session, Feedback


def home(request):
    return render(request, 'home.html')


def Attendeeregister(request):
    if request.method == "POST":
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            messages.error(request, "Passwords do not match!")
            return redirect('Attendeeregister')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('Attendeeregister')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect('Attendeeregister')

        user = User.objects.create_user(username=username, email=email, password=password)
        Attendee.objects.create(user=user, fullname=fullname, email=email, role='attendee')

        messages.success(request, "Registration successful! Please login.")
        return redirect('Attendeelogin')

    return render(request, 'Attendeeregister.html')


def Attendeelogin(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            if hasattr(user, 'attendee'):
                login(request, user)
                messages.success(request, "Login successful!")
                return redirect('Attendeehomepage')
            else:
                messages.error(request, "Only attendees can log in here.")
                return redirect('Attendeelogin')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('Attendeelogin')

    return render(request, 'Attendeelogin.html')


@login_required
def Attendeehomepage(request):
    user = request.user
    sessions = Session.objects.filter(created_by_admin=True)

    if request.method == "POST":
        if "edit_profile" in request.POST:
            username = request.POST.get('username')
            email = request.POST.get('email')
            password = request.POST.get('password')
            user.username = username
            user.email = email
            if password:
                user.set_password(password)
            user.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('Attendeehomepage')

        elif "feedback" in request.POST:
            session_id = request.POST.get('session_id')
            content = request.POST.get('feedback')
            session = Session.objects.get(id=session_id)
            Feedback.objects.create(session=session, user=user, feedback=content)
            messages.success(request, "Feedback submitted successfully!")
            return redirect('Attendeehomepage')

    return render(request, 'Attendeehomepage.html', {'user': user, 'sessions': sessions})


def speakerrgister(request):
    if request.method == "POST":
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            messages.error(request, "Passwords do not match!")
            return redirect('speakerrgister')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('speakerrgister')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect('speakerrgister')

        user = User.objects.create_user(username=username, email=email, password=password)
        Speaker.objects.create(user=user, fullname=fullname, email=email, role='speaker')

        messages.success(request, "Registration successful! Please login.")
        return redirect('Speakerlogin')

    return render(request, 'speakerrgister.html')


def Speakerlogin(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            if hasattr(user, 'speaker'):
                login(request, user)
                messages.success(request, "Login successful!")
                return redirect('speakerhomepage')
            else:
                messages.error(request, "Only speakers can log in here.")
                return redirect('Speakerlogin')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('Speakerlogin')

    return render(request, 'Speakerlogin.html')


@login_required
def speakerhomepage(request):
    sessions = Session.objects.filter(speaker=request.user).order_by('date', 'time')

    if request.method == "POST":
        new_username = request.POST.get('username')
        new_email = request.POST.get('email')
        new_first_name = request.POST.get('first_name')
        new_last_name = request.POST.get('last_name')
        new_password = request.POST.get('password')

        user = request.user
        user.username = new_username
        user.email = new_email
        user.first_name = new_first_name
        user.last_name = new_last_name
        if new_password:
            user.set_password(new_password)
            from django.contrib.auth import update_session_auth_hash
            update_session_auth_hash(request, user)
        user.save()
        messages.success(request, "Profile updated successfully!")
        return redirect('speakerhomepage')

    return render(request, 'speakerhomepage.html', {'sessions': sessions})


def video_call(request, session_id):
    session = get_object_or_404(Session, id=session_id)
    return render(request, 'videocall.html', {'session': session})


def submit_feedback(request):
    if request.method == "POST":
        session_id = request.POST.get("session_id")
        feedback_text = request.POST.get("feedback")

        if session_id and feedback_text:
            session = Session.objects.get(id=session_id)
            Feedback.objects.create(session=session, user=request.user, feedback=feedback_text)
            messages.success(request, "Feedback submitted successfully!")
        else:
            messages.error(request, "Please write something before submitting.")

    return redirect('Attendeehomepage')
