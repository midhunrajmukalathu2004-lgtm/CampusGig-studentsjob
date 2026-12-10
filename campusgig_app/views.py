from django.shortcuts import render,redirect,get_object_or_404
from django.db.models import Q
from django.views.decorators.http import require_POST
from .models import Tb_student,Tb_user,Tb_employer,Tb_jobs,Tb_applications,Tb_contact
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import JobForm
from django.utils import timezone

# Create your views here.

def home(request):
    return render(request,'home.html')
def register(request):
    if request.method == 'POST':
        full_name = request.POST['full_name']
        dob = request.POST['date_of_birth']
        gender = request.POST['gender']
        email = request.POST['email']
        phone = request.POST['phone']
        alternate_phone = request.POST['alternate_phone']
        college_name = request.POST['college_name']
        college_place = request.POST['college_place']
        course =  request.POST['course']
        specialization = request.POST['specialization']
        study_year = request.POST['study_year']
        graduation_year = request.POST['graduation_year']
        address = request.POST['address']
        city = request.POST['city']
        district = request.POST['district']
        state = request.POST['state']
        pincode = request.POST['pincode']
        skills = request.POST['skills']
        preferred_job = request.POST['preferred_job']
        work_type = request.POST['work_type']
        availability = request.POST['availability']
        experience = request.POST['experience']
        resume = request.FILES['resume']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            return render(request,'register.html',{'Error':'Password doesnot match'})
        if Tb_user.objects.filter(email=email).exists():
            return render(request,'register.html',{
                'Error':'Email Id exists'
            })

        user = Tb_user.objects.create(
            name = full_name,
            email = email,
            password = password,
            user_role = 'student'
        )

        Tb_student.objects.create(
            user=user,
            full_name=full_name,
            date_of_birth=dob,
            gender=gender,
            email=email,
            phone=phone,
            alternate_phone=alternate_phone,
            college_name=college_name,
            college_place=college_place,
            course=course,
            specialization=specialization,
            study_year=study_year,
            graduation_year=graduation_year,
            address=address,
            city=city,
            district=district,
            state=state,
            pincode=pincode,
            skills=skills,
            preferred_job=preferred_job,
            work_type=work_type,
            availability=availability,
            experience=experience,
            resume=resume
            )
        return redirect('login')
    return render(request,'register.html')

def login(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        student = Tb_user.objects.filter(email=email,password=password,user_role = 'student')
        employer = Tb_user.objects.filter(email = email,password=password,user_role='employer')
        admin = Tb_user.objects.filter(email=email,password=password,user_role='admin')

        if student:
            for x in student:
                request.session['my_id']=x.id
            return redirect('student_home')
        elif employer:
            for x in employer:
                request.session['my_id']=x.id
            return redirect('employer_home') 

        elif admin:
            for x in admin:
                request.session['id']=x.id
            return redirect('admin_home')     
        else:
            return render(request,'login.html',{'Error':'Invalid credentials'}) 
    else:
        return render(request,'login.html')

def logout(request):
    request.session.flush()
    return redirect('home')    

def employer_register(request):
    if request.method == 'POST':
        employer_name = request.POST['employer_name']
        phone =  request.POST['phone']
        email = request.POST['email']
        designation = request.POST['designation'] 
        company_name = request.POST['company_name']
        industry = request.POST['industry']
        company_details = request.POST['company_details']
        website = request.POST['website']
        company_size = request.POST['company_size']
        company_address = request.POST['company_address']
        company_city = request.POST['company_city']
        company_district = request.POST['company_district']
        company_state = request.POST['company_state']
        company_pincode = request.POST['company_pincode']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            return render(request,'register.html',{'Error':'Password doesnot match'})
        if Tb_user.objects.filter(email=email).exists():
            return render(request,'register.html',{'Error':'Email Id exists'})

        user = Tb_user.objects.create(
            name = employer_name,
            email = email,
            password = password,
            user_role = 'employer'
        )
        

        Tb_employer(
            user = user,
            employer_name = employer_name,
            phone = phone,
            email = email,
            designation = designation,
            company_name = company_name,
            industry = industry,
            company_details = company_details,
            website = website,
            company_size = company_size,
            company_address = company_address,
            company_city = company_city,
            company_district = company_district,
            company_state = company_state,
            company_pincode = company_pincode
        ).save()
        return redirect('login')
    return render(request,'register.html')



# ==========================STUDENT====================================


def student_home(request):
    if request.session['my_id']:
      recent_jobs = Tb_jobs.objects.filter(status='Active')
      student = Tb_student.objects.get (user_id=request.session['my_id'] )
      return render(request,'student/student_home.html',{
        'student':student,
        'recent_jobs':recent_jobs
    })



def student_profile(request):

    if 'my_id' in request.session:

        student = Tb_student.objects.get(
            user_id=request.session['my_id']
        )

        if request.method == 'POST':

            student.full_name = request.POST.get('full_name')
            student.dob = request.POST.get('dob') or None
            student.gender = request.POST.get('gender')
            student.email = request.POST.get('email')
            student.phone = request.POST.get('phone')
            student.alternate_phone = request.POST.get('alternate_phone')

            student.college_name = request.POST.get('college_name')
            student.study_year = request.POST.get('study_year')
            student.graduation_year = request.POST.get('graduation_year')

            student.skills = request.POST.get('skills')
            student.preferred_job = request.POST.get('preferred_job')
            student.work_type = request.POST.get('work_type')
            student.availability = request.POST.get('availability')
            student.experience = request.POST.get('experience')

            student.address = request.POST.get('address')
            student.city = request.POST.get('city')
            student.district = request.POST.get('district')
            student.state = request.POST.get('state')
            student.pincode = request.POST.get('pincode')

            if request.FILES.get('resume'):
                student.resume = request.FILES['resume']

            student.save()

            messages.success(request, 'Profile updated successfully!')

            return redirect('student_profile')

        return render(request, 'student/student_profile.html', {
            'student': student
        })

    return redirect('login')

def job_view(request, job_id):

    if 'my_id' not in request.session:
        return redirect('login')

    job = get_object_or_404(Tb_jobs,id=job_id,status='Active')

    employer = job.employer

    return render(request, 'student/job_view.html', {'job': job,'employer': employer})




def job_application(request, job_id):

    if 'my_id' not in request.session:
        return redirect('login')

    job = Tb_jobs.objects.get(id=job_id)
    student = Tb_student.objects.get(user_id=request.session['my_id'])

    if request.method == 'POST':
        cover_letter = request.POST.get('cover_letter')
        resume = request.FILES.get('resume')
        Tb_applications.objects.create(student = student,job=job,cover_letter=cover_letter,resume=resume)
        return redirect('student_home')
    

    return render(request, 'student/job_application.html', {
        'job': job,
        'student':student
    })

def contact_page(request):
    if request.session['my_id']:
        return render(request,'student/contact.html')

def contact_message(request):
    if 'my_id' not in request.session:
        return redirect('login')
    if request.method == 'POST':
        name= request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        subject = request.POST['subject']
        message = request.POST['message']

        Tb_contact.objects.create(
            name = name,
            email = email,
            phone = phone,
            subject = subject,
            message= message
        )
        print("data saved")
        return redirect('contact_page')
    return render(request,'student/student_home.html')

def explore_jobs(request):

    search = request.GET.get('search', '').strip()
    location = request.GET.get('location', '').strip()

    jobs = Tb_jobs.objects.filter(status='Active')

    # Search by job title, description, or skills
    if search:
        jobs = jobs.filter(
            Q(job_title__icontains=search) |
            Q(job_description__icontains=search) |
            Q(required_skills__icontains=search)
        )

    # Search by job location
    if location:
        jobs = jobs.filter(
            job_location__icontains=location
        )

    context = {
        'jobs': jobs,
        'search': search,
        'location': location,
    }

    return render(request, 'student/explore_jobs.html', context)
        


    
 










# ============================ADMIN=================================

def admin_home(request):
    # if request.session.get('my_id'):
    if request.session['id']:
        context = {
            'student_count': Tb_student.objects.count(),
            'employer_count': Tb_employer.objects.count(),
            'user_count': Tb_user.objects.exclude(user_role='admin').count(),
            'job_count': Tb_jobs.objects.count(),
            'students': Tb_student.objects.all().order_by('-id'),
            'employers': Tb_employer.objects.all().order_by('-id'),
            'recent_students': Tb_student.objects.all().order_by('-id')[:5],
            }
        
        return render(request,'admin/admin_home.html',context)
    return render(request,'login.html')

def admin_managestudent(request):
    if request.session.get('id'):
        students=Tb_student.objects.all().order_by('id')
        student_count=Tb_student.objects.count()
    return render(request,'admin/admin_managestudent.html',{'students':students,'student_count':student_count})




@require_POST
def admin_change_student_status(request, id):

    if request.session.get('id'):

        user = get_object_or_404(User, id=id)

        status = request.POST.get('status')

        if status == 'active':
            user.is_active = True

        elif status == 'inactive':
            user.is_active = False

        user.save()

    return redirect('admin_managestudent')

def admin_manageemployer(request):

    
    if not request.session.get('id'):
        return redirect('login')

    
    employers = Tb_employer.objects.all().order_by('id')

    
    employer_count = Tb_employer.objects.count()

   
    company_count = (
    Tb_employer.objects
    .exclude(company_name__isnull=True)
    .exclude(company_name__exact='')
    .values('company_name')
    .distinct()
    .count()
    )
    
    job_count = Tb_jobs.objects.count()

    
    search = request.GET.get('search', '')

    if search:
        employers = employers.filter(
            Q(employer_name__icontains=search) |
            Q(company_name__icontains=search) |
            Q(email__icontains=search) |
            Q(industry__icontains=search)
        )

    context = {
        'employers': employers,
        'employer_count': employer_count,
        'company_count': company_count,
        'job_count': job_count,
        'search': search
    }
    return render( request,'admin/admin_manageemployer.html',context)

def admin_view_employer(request, id):

    if not request.session.get('id'):
        return redirect('login')

    employer = get_object_or_404(
        Tb_employer,
        id=id
    )

    return render(request,'admin/admin_view_employer.html',{'employer': employer})

def admin_managejobs(request):

    if request.session.get('id'):

        jobs = Tb_jobs.objects.all().order_by('id')

        # Get search and filter values
        search = request.GET.get('search', '')
        selected_type = request.GET.get('job_type', '')
        selected_status = request.GET.get('status', '')

        # Search by job title or company name
        if search:
            jobs = jobs.filter(
                Q(job_title__icontains=search) |
                Q(employer__company_name__icontains=search)
            )

        # Filter by job type
        if selected_type:
            jobs = jobs.filter(job_type=selected_type)

        # Filter by status
        if selected_status:
            jobs = jobs.filter(status=selected_status)

        # Dashboard counts
        job_count = Tb_jobs.objects.count()

        active_jobs = Tb_jobs.objects.filter(status='Active').count()

        inactive_jobs = Tb_jobs.objects.filter(status='Closed').count()

        today = timezone.localdate()

        expired_jobs = Tb_jobs.objects.filter(
            application_deadline__lt=today
        ).count()

        context = {
            'jobs': jobs,
            'job_count': job_count,
            'active_jobs': active_jobs,
            'inactive_jobs': inactive_jobs,
            'expired_jobs': expired_jobs,
            'search': search,
            'selected_type': selected_type,
            'selected_status': selected_status,
        }

        return render(request, 'admin/admin_managejobs.html', context)

    else:
        return redirect('admin_login')

def application_view(request):
    if request.session['id']:
        applications = Tb_applications.objects.all()
        context={
            'applications':applications
        }
        return render(request,'admin/admin_jobapplication.html',context)    

# def contact(request):
#     return render(request,'admin/admin_contact.html')

def contact(request):

    contact_messages = Tb_contact.objects.all().order_by('-id')



    return render(
        request,
        'admin/admin_contact.html',
        {
            'contact_messages': contact_messages
        }
    )
# def delete_contact(request, id):
#     if request.method == 'POST':
#         contact = get_object_or_404(Tb_contact, id=id)
#         contact.delete()
#         messages.success(request, 'Contact message deleted successfully.')

#     return redirect('contact')


def admin_view_job(request, job_id):

    if request.session.get('id'):

        job = Tb_jobs.objects.get(id=job_id)

        return render(request, 'admin/admin_view_job.html', {
            'job': job
        })

    return redirect('admin_login')













# ========================EMPLOYER=================================

def employer_home(request):

    # if not request.session.get('id'):
    #     return redirect('login')

    employer = Tb_employer.objects.get(
        user_id=request.session['my_id']
    )

    jobs = Tb_jobs.objects.filter(
        employer=employer
    ).order_by('-created_at')

    context = {
        'employer': employer,
        'job_count': jobs.count(),
        'active_job_count': jobs.filter(status='Active').count(),
        'recent_jobs': jobs[:5],
    }

    return render(request,'employer/employer_home.html',context)




def add_job(request):

    if not request.session.get('my_id'):
        return redirect('login')

    employer = Tb_employer.objects.get( user_id=request.session['my_id'])

    form = JobForm(request.POST or None)

    if form.is_valid():
        job = form.save(commit=False)
        job.employer = employer
        job.save()

        return redirect('employer_home')

    return render(request,'employer/add_job.html',{'form': form})



def job_details(request):

    if 'my_id' not in request.session:
        return redirect('login')

    employer = Tb_employer.objects.get(
        user_id=request.session['my_id']
    )

    jobs = Tb_jobs.objects.filter(
        employer=employer
    ).order_by('-id')

    return render(
        request,
        'employer/job_details.html',
        {'jobs': jobs}
    )


def job_edit(request, id):

    if 'my_id' not in request.session:
        return redirect('login')

    employer = Tb_employer.objects.get(
        user_id=request.session['my_id']
    )

    job = get_object_or_404(
        Tb_jobs,
        id=id,
        employer=employer
    )

    if request.method == 'POST':

        job.job_title = request.POST.get('job_title')
        job.job_description = request.POST.get('job_description')
        job.job_location = request.POST.get('job_location')
        job.job_type = request.POST.get('job_type')
        job.salary = request.POST.get('salary')
        job.required_skills = request.POST.get('required_skills')
        job.vacancies = request.POST.get('vacancies')
        job.application_deadline = request.POST.get('application_deadline')
        job.status = request.POST.get('status')

        job.save()

        return redirect('job_details')

    return render(request, 'employer/job_edit.html', {
        'job': job
    })





def application(request):

    if 'my_id' not in request.session:
        return redirect('login')

    employer = get_object_or_404(
        Tb_employer,
        user_id=request.session['my_id']
    )

    applications = Tb_applications.objects.filter(
        job__employer=employer
    )

    if request.method == 'POST':

        application_id = request.POST.get('application_id')
        status = request.POST.get('application_status')

        if status not in ['Shortlisted', 'Accepted', 'Rejected']:
            messages.error(request, 'Invalid status')
            return redirect('application')

        app = get_object_or_404(
            Tb_applications,
            id=application_id,
            job__employer=employer
        )

        app.application_status = status
        app.save()

        messages.success(
            request,
            f'Application {status} successfully'
        )

        return redirect('application')

    return render(
        request,
        'employer/application.html',
        {'applications': applications}
    )

