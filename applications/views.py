from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Application
from .forms import ApplyForm, StatusUpdateForm
from jobs.models import Job


@login_required
def apply_job(request, job_pk):
    job = get_object_or_404(Job, pk=job_pk, is_active=True)

    if request.user.is_recruiter():
        messages.error(request, 'Recruiters cannot apply for jobs.')
        return redirect('job_detail', pk=job_pk)

    if Application.objects.filter(applicant=request.user, job=job).exists():
        messages.warning(request, 'You have already applied for this job.')
        return redirect('job_detail', pk=job_pk)

    if request.method == 'POST':
        form = ApplyForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.applicant = request.user
            application.job = job
            application.save()
            messages.success(request, f'Application submitted for "{job.title}"!')
            return redirect('my_applications')
    else:
        form = ApplyForm()

    return render(request, 'applications/apply.html', {'form': form, 'job': job})


@login_required
def my_applications(request):
    applications = Application.objects.filter(applicant=request.user).select_related('job')
    return render(request, 'applications/my_applications.html', {'applications': applications})


@login_required
def application_detail(request, pk):
    application = get_object_or_404(Application, pk=pk)
    # allow applicant or recruiter who posted the job
    if application.applicant != request.user and application.job.recruiter != request.user:
        messages.error(request, 'Access denied.')
        return redirect('dashboard')
    return render(request, 'applications/application_detail.html', {'application': application})


@login_required
def update_status(request, pk):
    application = get_object_or_404(Application, pk=pk, job__recruiter=request.user)
    if request.method == 'POST':
        form = StatusUpdateForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, f'Status updated to "{application.get_status_display()}".')
    return redirect('job_applicants', job_pk=application.job.pk)


@login_required
def job_applicants(request, job_pk):
    job = get_object_or_404(Job, pk=job_pk, recruiter=request.user)
    applications = Application.objects.filter(job=job).select_related('applicant')
    status_form = StatusUpdateForm()
    return render(request, 'applications/job_applicants.html', {
        'job': job,
        'applications': applications,
        'status_form': status_form,
    })
