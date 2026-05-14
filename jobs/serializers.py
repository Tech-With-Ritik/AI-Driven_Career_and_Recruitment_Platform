from rest_framework import serializers
from .models import Job, Application


class JobSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.get_full_name', read_only=True)

    class Meta:
        model = Job
        fields = ['id', 'title', 'description', 'salary', 'location', 'created_by', 'created_by_name']
        read_only_fields = ['created_by']


class ApplicationSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    job_title = serializers.CharField(source='job.title', read_only=True)
    resume_url = serializers.SerializerMethodField()

    class Meta:
        model = Application
        fields = ['id', 'job', 'user', 'resume', 'user_name', 'job_title', 'resume_url']

    def get_resume_url(self, obj):
        if obj.resume:
            return obj.resume.url
        return None