# from django.db import models
# from django.contrib.auth.models import User

# class Attendee(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     fullname = models.CharField(max_length=100)
#     email = models.EmailField()
#     role = models.CharField(max_length=20, default='attendee')

#     def __str__(self):
#         return self.fullname


# class Speaker(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     fullname = models.CharField(max_length=100)
#     email = models.EmailField()
#     role = models.CharField(max_length=20, default='speaker')

#     def __str__(self):
#         return self.fullname

# from django.db import models
# from django.contrib.auth.models import User

# class Session(models.Model):
#     speaker = models.ForeignKey(User, on_delete=models.CASCADE)
#     title = models.CharField(max_length=200)
#     description = models.TextField()
#     date = models.DateField()
#     time = models.TimeField()

#     def __str__(self):
#         return self.title


# from django.db import models
# from django.contrib.auth.models import User

# class Material(models.Model):
#     speaker = models.ForeignKey(User, on_delete=models.CASCADE)
#     title = models.CharField(max_length=200)
#     description = models.TextField(blank=True)
#     file = models.FileField(upload_to='materials/')  # this folder will store uploaded files
#     uploaded_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.title

# from django.db import models
# from django.contrib.auth.models import User

# class Session(models.Model):
#     title = models.CharField(max_length=200)
#     description = models.TextField()
#     date = models.DateField()
#     time = models.TimeField()
#     speaker = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions')
#     created_by_admin = models.BooleanField(default=True)  

# # class Feedback(models.Model):
# #     session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='feedbacks')
# #     attendee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='feedbacks')
# #     content = models.TextField()
# #     created_at = models.DateTimeField(auto_now_add=True)

# # from django.db import models
# # from django.contrib.auth.models import User

# # class Feedback(models.Model):
# #     user = models.ForeignKey(User, on_delete=models.CASCADE)
# #     session = models.ForeignKey('Session', on_delete=models.CASCADE)
# #     feedback = models.TextField()
# #     submitted_at = models.DateTimeField(auto_now_add=True)

# #     def __str__(self):
# #         return f"{self.user.username} - {self.session.title}"

# from django.contrib.auth.models import User

# class Feedback(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     session = models.ForeignKey(Session, on_delete=models.CASCADE)
#     feedback = models.TextField()
#     submitted_at = models.DateTimeField(auto_now_add=True)
    



from django.db import models
from django.contrib.auth.models import User

class Attendee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    fullname = models.CharField(max_length=100)
    email = models.EmailField()
    role = models.CharField(max_length=20, default='attendee')

    def __str__(self):
        return self.fullname


class Speaker(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    fullname = models.CharField(max_length=100)
    email = models.EmailField()
    role = models.CharField(max_length=20, default='speaker')

    def __str__(self):
        return self.fullname


class Session(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    speaker = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions')
    created_by_admin = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class Material(models.Model):
    speaker = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to='materials/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    session = models.ForeignKey(Session, on_delete=models.CASCADE)
    feedback = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.session.title}"
