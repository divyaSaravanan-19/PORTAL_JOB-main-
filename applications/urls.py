from django.urls import path
from . import views

urlpatterns = [
    path('apply/<int:job_pk>/', views.apply_job, name='apply_job'),
    path('mine/', views.my_applications, name='my_applications'),
    path('<int:pk>/', views.application_detail, name='application_detail'),
    path('<int:pk>/status/', views.update_status, name='update_status'),
    path('job/<int:job_pk>/applicants/', views.job_applicants, name='job_applicants'),
]
