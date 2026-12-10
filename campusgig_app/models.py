from django.db import models

# Create your models here.
class Tb_user(models.Model):
    name = models.CharField(max_length=50,default='')
    email = models.EmailField(max_length=50,unique=True)
    password = models.CharField(max_length=50,default='')
    user_role=models.CharField(max_length=50,default='')

class Tb_student(models.Model):
    user = models.OneToOneField(
        Tb_user,
        on_delete=models.CASCADE

        )
    full_name = models.CharField(max_length=50,default='')
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=50)
    email = models.EmailField( max_length=254,unique=True)
    phone = models.CharField(max_length=10)
    alternate_phone=models.CharField(max_length=10)

    college_name=models.CharField(max_length=50,default='')
    college_place=models.CharField(max_length=50,default='')
    course=models.CharField(max_length=50,default='')
    specialization=models.CharField(max_length=50,default='')
    study_year=models.CharField(max_length=100)
    graduation_year=models.CharField(max_length=15)

    address=models.CharField(max_length=50,default='')
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=6)

    skills = models.TextField(blank=True)
    preferred_job = models.CharField(max_length=100)
    work_type = models.CharField(max_length=50, blank=True)
    availability = models.CharField(max_length=50, blank=True)
    experience = models.CharField(max_length=50, blank=True)
    resume = models.FileField(
       upload_to='resumes/',
       null=True,
       blank=True
       )

class Tb_employer(models.Model):

    user = models.OneToOneField(
        Tb_user,
        on_delete=models.CASCADE
    )

    employer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    email = models.EmailField(max_length=50,unique=True, default='')
    designation = models.CharField(max_length=100)

    company_name = models.CharField(max_length=150)
    industry = models.CharField(max_length=100)
    company_details = models.TextField()
    website = models.URLField(blank=True)
    company_size = models.CharField(max_length=50, blank=True)

    company_address = models.TextField()
    company_city = models.CharField(max_length=100)
    company_district = models.CharField(max_length=100)
    company_state = models.CharField(max_length=100)
    company_pincode = models.CharField(max_length=6)

class Tb_jobs(models.Model):
    employer = models.ForeignKey(Tb_employer,on_delete=models.CASCADE,related_name='jobs')
    job_title = models.CharField(max_length=100)
    job_description = models.TextField()
    job_location = models.CharField(max_length=100)
    job_type = models.CharField(max_length=50,choices=[
        ('Full Time','Full Time'),
        ('Part Time', 'Part Time'),
        ('Internship', 'Internship'),
        ('Weekend', 'Weekend'),
    ]) 

    salary = models.CharField(max_length=100,blank=True,null=True)
    required_skills = models.TextField(blank=True,null=True)
    vacancies = models.PositiveIntegerField(default=1)
    application_deadline = models.DateField()

    status = models.CharField(max_length=20, choices=[
            ('Active', 'Active'),
            ('Inactive', 'Inactive'),
        ],
        default='Active'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.job_title

class Tb_applications(models.Model):

    student = models.ForeignKey(Tb_student,on_delete=models.CASCADE)

    job = models.ForeignKey(Tb_jobs, on_delete=models.CASCADE)

    cover_letter = models.TextField(blank=True, null=True)

    resume = models.FileField( upload_to='applications/resumes/',blank=True,null=True)

    application_status = models.CharField(max_length=20,default='Pending')

    applied_at = models.DateTimeField(auto_now_add=True)
     
    def __str__(self):
        return f"{self.student.full_name} - {self.job.job_title}"

class Tb_contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True, null=True)
    subject = models.CharField(max_length=100)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name       
    
