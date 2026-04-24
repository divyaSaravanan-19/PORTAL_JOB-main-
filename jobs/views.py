from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Job
from .forms import JobPostForm, JobSearchForm
from applications.models import Application


def home(request):
    recent_jobs = Job.objects.filter(is_active=True).order_by('-created_at')[:6]
    total_jobs = Job.objects.filter(is_active=True).count()
    total_companies = Job.objects.filter(is_active=True).values('company').distinct().count()
    context = {
        'recent_jobs': recent_jobs,
        'total_jobs': total_jobs,
        'total_companies': total_companies,
    }
    return render(request, 'home.html', context)


def job_list(request):
    form = JobSearchForm(request.GET)
    jobs = Job.objects.filter(is_active=True)

    if form.is_valid():
        q = form.cleaned_data.get('q')
        location = form.cleaned_data.get('location')
        job_type = form.cleaned_data.get('job_type')
        experience = form.cleaned_data.get('experience')

        if q:
            jobs = jobs.filter(
                Q(title__icontains=q) |
                Q(company__icontains=q) |
                Q(skills__icontains=q) |
                Q(description__icontains=q)
            )
        if location:
            jobs = jobs.filter(location__icontains=location)
        if job_type:
            jobs = jobs.filter(job_type=job_type)
        if experience:
            jobs = jobs.filter(experience=experience)

    applied_job_ids = []
    if request.user.is_authenticated:
        applied_job_ids = Application.objects.filter(
            applicant=request.user
        ).values_list('job_id', flat=True)

    return render(request, 'jobs/job_list.html', {
        'jobs': jobs,
        'form': form,
        'applied_job_ids': applied_job_ids,
    })


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    has_applied = False
    if request.user.is_authenticated:
        has_applied = Application.objects.filter(applicant=request.user, job=job).exists()
    return render(request, 'jobs/job_detail.html', {'job': job, 'has_applied': has_applied})


@login_required
def post_job(request):
    if not request.user.is_recruiter():
        messages.error(request, 'Only recruiters can post jobs.')
        return redirect('job_list')
    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = request.user
            job.save()
            messages.success(request, f'Job "{job.title}" posted successfully!')
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobPostForm(initial={'company': request.user.company_name})
    return render(request, 'jobs/post_job.html', {'form': form})


@login_required
def edit_job(request, pk):
    job = get_object_or_404(Job, pk=pk, recruiter=request.user)
    if request.method == 'POST':
        form = JobPostForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job updated successfully!')
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobPostForm(instance=job)
    return render(request, 'jobs/post_job.html', {'form': form, 'edit': True, 'job': job})


@login_required
def delete_job(request, pk):
    job = get_object_or_404(Job, pk=pk, recruiter=request.user)
    if request.method == 'POST':
        job.delete()
        messages.success(request, 'Job deleted.')
        return redirect('dashboard')
    return render(request, 'jobs/confirm_delete.html', {'job': job})


@login_required
def dashboard(request):
    user = request.user
    context = {'user': user}

    if user.is_recruiter():
        my_jobs = Job.objects.filter(recruiter=user).order_by('-created_at')
        total_applications = Application.objects.filter(job__recruiter=user).count()
        context.update({
            'my_jobs': my_jobs,
            'total_applications': total_applications,
        })
    else:
        my_applications = Application.objects.filter(applicant=user).select_related('job').order_by('-applied_at')
        context.update({'my_applications': my_applications})

    return render(request, 'jobs/dashboard.html', context)
