from django.contrib import admin
from django.urls import path
from .import views



urlpatterns = [
    path('',views.home,name='home'),
    path('register/',views.register,name='register'),
    path('login/',views.login,name='login'),
    path('student_home/',views.student_home,name='student_home'),
    path('employer_register/',views.employer_register,name='employer_register'),
    path('employer_home/',views.employer_home,name='employer_home'),
    path('admin_home/',views.admin_home,name='admin_home'),
    path('admin_managestudent/',views.admin_managestudent,name='admin_managestudent'),
    # path('admin_deletestudent//<int:id>/',views.admin_deletestudent,name='admin_deletestudent'),
    path('logout/',views.logout,name='logout'),
    # path('admin_change_student_status/<int:id>/',views.admin_change_student_status,name='admin_change_student_status'),
    path('admin_manageemployer/',views.admin_manageemployer,name='admin_manageemployer'),
    path('admin_view_employer/<int:id>/',views.admin_view_employer,name='admin_view_employer'),
    path('add_job/',views.add_job,name='add_job'),
    path('admin_managejobs/',views.admin_managejobs,name='admin_managejobs'),
    path('job_details/',views.job_details,name='job_details'),
    path('job_edit/<int:id>/',views.job_edit,name='job_edit'),
    path('student_profile/',views.student_profile,name='student_profile'),
    path('job_view/<int:job_id>/',views.job_view,name='job_view'),
    path('job_application/<int:job_id>/',views.job_application,name='job_application'),
    path('application/',views.application,name='application'),
    path('application_view/',views.application_view,name='application_view'),
    path('contact/',views.contact,name='contact'),
    #  path('delete_contact/<int:id>/', views.delete_contact, name='delete_contact'),
    path('contact_page/',views.contact_page,name='contact_page'),
    path('contact_message/',views.contact_message,name='contact_message'),
    # path('message_view/',views.message_view,name='message_view')
    path('explore_jobs/', views.explore_jobs, name='explore_jobs'),
    path('admin_view_job/<int:job_id>/', views.admin_view_job, name='admin_view_job'),
    # path('employer_contact/', views.employer_contact, name='employer_contact'),

   
    


    
    

]
