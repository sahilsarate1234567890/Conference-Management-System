from django.urls import path
from . import views
urlpatterns = [
    path('', views.home,name='home'),
    path('home/', views.home,name='home'),
    path('Attendeeregister/', views.Attendeeregister,name='Attendeeregister'),
    path('Attendeelogin/', views.Attendeelogin,name='Attendeelogin'),
    path('speakerrgister/', views.speakerrgister,name='speakerrgister'),
    path('Speakerlogin/', views.Speakerlogin,name='Speakerlogin'),
    path('speakerhomepage/', views.speakerhomepage,name='speakerhomepage'),
    path('Attendeehomepage/', views.Attendeehomepage,name='Attendeehomepage'),
   path('videocall/<int:session_id>/', views.video_call, name='videocall'),
    path('submit_feedback/', views.submit_feedback, name='submit_feedback'),

   
]
    
    
