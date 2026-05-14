from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    JobViewSet,
    apply_job,
    recruiter_applications,
    admin_stats,
    jobs_list,
    create_job_view,
    recruiter_dashboard_view,
    admin_dashboard_view,
    real_time_jobs_api,
    real_time_jobs_view,
    dynamic_page_view
)

router = DefaultRouter()

router.register("jobs", JobViewSet)

urlpatterns = [
    # DRF API Router
    path("api/", include(router.urls)),

    # Custom API endpoints
    path(
        "api/apply/",
        apply_job
    ),

    path(
        "api/recruiter-applications/",
        recruiter_applications
    ),

    path(
        "api/admin-stats/",
        admin_stats
    ),

    # Real-Time Jobs API Proxy
    path(
        "api/real-time-jobs-api/",
        real_time_jobs_api,
        name="real_time_jobs_api"
    ),

    # Home page and template views
    path(
        "",
        jobs_list,
        name="home"
    ),

    path(
        "jobs/",
        jobs_list,
        name="jobs"
    ),

    path(
        "create-job/",
        create_job_view,
        name="create_job"
    ),

    path(
        "recruiter-dashboard/",
        recruiter_dashboard_view,
        name="recruiter_dashboard"
    ),

    path(
        "admin-dashboard/",
        admin_dashboard_view,
        name="admin_dashboard"
    ),

    path(
        "real-time-jobs/",
        real_time_jobs_view,
        name="real_time_jobs"
    ),

    path(
        "page/<slug:slug>/",
        dynamic_page_view,
        name="custom_page"
    ),
]