from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.conf import settings
import requests
from rest_framework import viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import (
    IsAuthenticated,
    IsAdminUser
)
from rest_framework.response import Response

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Job, Application, CustomPage
from .serializers import (
    JobSerializer,
    ApplicationSerializer
)
from .permissions import IsRecruiter
from .pagination import JobPagination


# ===============================
# JOB VIEWSET (CRUD)
# ===============================

class JobViewSet(viewsets.ModelViewSet):

    queryset = Job.objects.all()

    serializer_class = JobSerializer

    pagination_class = JobPagination

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    search_fields = [
        "title",
        "location"
    ]

    filterset_fields = [
        "salary",
        "location"
    ]

    ordering_fields = [
        "salary"
    ]


    # Role-based permissions

    def get_permissions(self):

        if self.action == "create":

            return [
                IsAuthenticated(),
                IsRecruiter()
            ]

        return [
            IsAuthenticated()
        ]


    # Save recruiter automatically

    def perform_create(self, serializer):

        serializer.save(
            created_by=self.request.user
        )


# ===============================
# APPLY JOB API
# ===============================

@api_view(["POST"])
@permission_classes([IsAuthenticated])

def apply_job(request):

    serializer = ApplicationSerializer(
        data=request.data
    )

    if serializer.is_valid():

        serializer.save(
            user=request.user
        )

        return Response({
            "message":
            "Applied Successfully"
        })

    return Response(serializer.errors)


# ===============================
# RECRUITER APPLICATION TRACKING
# ===============================

@api_view(["GET"])
@permission_classes([IsAuthenticated, IsRecruiter])

def recruiter_applications(request):

    applications = Application.objects.filter(

        job__created_by=request.user

    )

    serializer = ApplicationSerializer(

        applications,
        many=True

    )

    return Response(serializer.data)


# ===============================
# ADMIN DASHBOARD ANALYTICS
# ===============================

@api_view(["GET"])
@permission_classes([IsAuthenticated, IsAdminUser])

def admin_stats(request):

    total_jobs = Job.objects.count()

    total_applications = Application.objects.count()

    return Response({

        "total_jobs": total_jobs,

        "total_applications": total_applications

    })


# ===============================
# TEMPLATE VIEWS
# ===============================

def jobs_list(request):
    return render(request, 'jobs.html')


@login_required
def create_job_view(request):
    if request.user.role != 'recruiter':
        messages.error(request, 'Only recruiters can post jobs.')
        return redirect('jobs')

    if request.method == 'POST':
        serializer = JobSerializer(data=request.POST)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            messages.success(request, 'Job posted successfully!')
            return redirect('recruiter_dashboard')
        else:
            messages.error(request, 'Error creating job. Please check the form.')

    return render(request, 'create_job.html')


@login_required
def recruiter_dashboard_view(request):
    if request.user.role != 'recruiter':
        messages.error(request, 'Access denied.')
        return redirect('jobs')

    return render(request, 'recruiter_dashboard.html')


@login_required
def admin_dashboard_view(request):
    if request.user.role != 'admin':
        messages.error(request, 'Access denied.')
        return redirect('jobs')

    return render(request, 'admin_dashboard.html')

# ===============================
# REAL-TIME JOBS (JSEARCH API)
# ===============================

def real_time_jobs_view(request):
    return render(request, 'realtime_jobs.html')

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def real_time_jobs_api(request):
    query = request.GET.get('query', 'developer')
    page = request.GET.get('page', '1')
    
    url = "https://jsearch.p.rapidapi.com/search"
    querystring = {
        "query": query,
        "page": page,
        "num_pages": "1"
    }
    
    headers = {
        "X-RapidAPI-Key": settings.RAPIDAPI_KEY,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }
    
    try:
        response = requests.get(url, headers=headers, params=querystring)
        response.raise_for_status()
        return Response(response.json())
    except requests.exceptions.RequestException as e:
        return Response({"error": str(e)}, status=500)

# ===============================
# DYNAMIC PAGES (CMS)
# ===============================

def dynamic_page_view(request, slug):
    page = get_object_or_404(CustomPage, slug=slug)
    return render(request, 'custom_page.html', {'page': page})