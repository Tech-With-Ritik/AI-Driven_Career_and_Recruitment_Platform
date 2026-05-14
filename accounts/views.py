from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .models import CandidateProfile
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import UserSerializer, LoginSerializer


# API Views
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': serializer.data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Template Views
def register_view(request):
    if request.method == 'POST':
        serializer = UserSerializer(data=request.POST)
        if serializer.is_valid():
            user = serializer.save()
            
            # Create CandidateProfile if role is seeker
            if user.role == 'seeker':
                phone_number = request.POST.get('phone_number')
                skills = request.POST.get('skills')
                experience = request.POST.get('experience')
                education = request.POST.get('education')
                resume = request.FILES.get('resume')
                
                CandidateProfile.objects.create(
                    user=user,
                    phone_number=phone_number,
                    skills=skills,
                    experience=experience,
                    education=education,
                    resume=resume
                )
                
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        else:
            for error in serializer.errors.values():
                messages.error(request, error[0])
    return render(request, 'register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if user.role == 'admin':
                return redirect('admin_dashboard')
            elif user.role == 'recruiter':
                return redirect('recruiter_dashboard')
            else:
                return redirect('profile')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')

@login_required
def profile_view(request):
    if request.user.role == 'seeker':
        profile = get_object_or_404(CandidateProfile, user=request.user)
        return render(request, 'profile.html', {'profile': profile})
    else:
        return redirect('jobs')

def logout_view(request):
    logout(request)
    return redirect('login')
