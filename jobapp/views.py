from rest_framework import generics
from jobapp.models import ChoiceInfo
from .serializers import ChoiceInfoSerializer

class ChoiceInfoListView(generics.ListAPIView):
    queryset = ChoiceInfo.objects.all()
    serializer_class = ChoiceInfoSerializer

from rest_framework import viewsets
from jobapp.models import Job
from .serializers import JobSerializer

class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer

# jobapp/views.py
from rest_framework import viewsets
from .models import Joblistingcard
from .serializers import JoblistingcardSerializer

class JoblistingcardViewSet(viewsets.ModelViewSet):
    queryset = Joblistingcard.objects.all()
    serializer_class = JoblistingcardSerializer


# jobapp/views.py

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import MainSection
from .serializers import MainSectionSerializer

@api_view(['GET'])
def mainsection_list(request):
    queryset = MainSection.objects.all()

    # Filters
    skill = request.GET.get('skill')
    location = request.GET.get('location')
    experience = request.GET.get('experience')

    if skill:
        queryset = queryset.filter(skills__icontains=skill)
    if location:
        queryset = queryset.filter(location__icontains=location)
    if experience:
        queryset = queryset.filter(experience__icontains=experience)

    serializer = MainSectionSerializer(queryset, many=True)
    return Response(serializer.data)


# jobapp/views.py
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import NewsletterSubscriber
from .serializers import NewsletterSubscriberSerializer

@api_view(['POST'])
def newsletter_subscribe(request):
    serializer = NewsletterSubscriberSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Subscribed successfully!"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


from rest_framework import viewsets
from .models import Company
from .serializers import CompanySerializer

class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer


# signup/jobseeker
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer, UserSerializer
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User

class RegisterAPIView(APIView):
    permission_classes = []  # AllowAny - or explicitly allow
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, _ = Token.objects.get_or_create(user=user)
            user_data = UserSerializer(user).data
            return Response({
                "user": user_data,
                "token": token.key,
                "message": "User created successfully."
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#login/jobseeker
# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

class JobseekerLoginView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response(
                {"detail": "Username and password are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = authenticate(username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                "message": "Login successful",
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "username": user.username,
            }, status=status.HTTP_200_OK)
        return Response({"message": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

#forgetpassword/jobseeker
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings

class ForgotPasswordView(APIView):
    def post(self, request):
        email = request.data.get('email')

        if not email:
            return Response({'error': 'Email is required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({'error': 'User with this email does not exist'}, status=status.HTTP_404_NOT_FOUND)

        # Create reset link (placeholder, can be JWT or token-based)
        reset_link = f"http://localhost:5173/Job-portal/jobseeker/login/forgotpassword/createpassword?email={email}"

        # Send Email
        send_mail(
            subject="Password Reset Link",
            message=f"Click the link to reset your password: {reset_link}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )

        return Response({'message': 'Password reset link sent to your email.'}, status=status.HTTP_200_OK)

#reset password/jobseeker
# accounts/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

class ResetPasswordView(APIView):
    def post(self, request):
        email = request.data.get("email")
        new_password = request.data.get("newPassword")

        if not email or not new_password:
            return Response({"error": "Email and password are required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "User with this email does not exist."}, status=status.HTTP_404_NOT_FOUND)

        # Update password
        user.password = make_password(new_password)
        user.save()

        return Response({"message": "Password reset successful."}, status=status.HTTP_200_OK)


# appliedjobs/views.py
from rest_framework import viewsets
from .models import AppliedJobscard
from .serializers import AppliedJobscardSerializer

class AppliedJobscardViewSet(viewsets.ModelViewSet):
    queryset = AppliedJobscard.objects.all()
    serializer_class = AppliedJobscardSerializer


#companiestab
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import JCompany
from .serializers import JCompanySerializer

class JCompaniesListAPI(APIView):
    def get(self, request):
        companies = JCompany.objects.all()
        serializer = JCompanySerializer(companies, many=True)
        return Response(serializer.data)

#mainsection
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import JMainSection
from .serializers import JMainSectionSerializer

class JMainSectionSearchView(APIView):
    def get(self, request):
        skill = request.GET.get("skill", "")
        location = request.GET.get("location", "")
        experience = request.GET.get("experience", "")

        data = JMainSection.objects.all()

        if skill:
            data = data.filter(title__icontains=skill) | data.filter(skills__icontains=skill)

        if location:
            data = data.filter(location__icontains=location)

        if experience:
            data = data.filter(experience__icontains=experience)

        serializer = JMainSectionSerializer(data, many=True)
        return Response(serializer.data)

#jobsbycompany
from rest_framework import viewsets
from .models import JobsByCompany
from .serializers import JobsByCompanySerializer

class JobsByCompanyViewSet(viewsets.ModelViewSet):
    queryset = JobsByCompany.objects.all()
    serializer_class = JobsByCompanySerializer


#jobstab
# jobs/views.py
from rest_framework.generics import ListAPIView
from .models import Jobstab
from .serializers import JobstabSerializer
from django.db.models import Q

class JobstabListView(ListAPIView):
    serializer_class = JobstabSerializer

    def get_queryset(self):
        queryset = Jobstab.objects.all()

        search = self.request.query_params.get("search")
        location = self.request.query_params.get("location")
        experience = self.request.query_params.get("experience")

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(company__icontains=search) |
                Q(skills__icontains=search)
            )

        if location:
            queryset = queryset.filter(location__icontains=location)

        if experience:
            queryset = queryset.filter(experience__icontains=experience)

        return queryset

#savedjobs,appliedjobs
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from jobapp.models import SavedJob, AppliedJobs
from .serializers import SavedJobSerializer, AppliedJobsSerializer

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def get_saved_jobs(request):
    saved = SavedJob.objects.filter(user=request.user)
    serializer = SavedJobSerializer(saved, many=True)
    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def get_applied_jobs(request):
    applied = AppliedJobs.objects.filter(user=request.user)
    serializer = AppliedJobsSerializer(applied, many=True)
    return Response(serializer.data)


#opportunities
# opportunities/views.py
from rest_framework import generics
from jobapp.models import Opportunity
from .serializers import OpportunitySerializer

class OpportunityList(generics.ListCreateAPIView):
    queryset = Opportunity.objects.all()
    serializer_class = OpportunitySerializer

#opportunitycard
from rest_framework import viewsets
from .models import OpportunitiesCard
from .serializers import OpportunitiesCardSerializer

class OpportunitiesCardViewSet(viewsets.ModelViewSet):
    queryset = OpportunitiesCard.objects.all()
    serializer_class = OpportunitiesCardSerializer


#opportunityoverview
from rest_framework import viewsets
from .models import OpportunityOverview
from .serializers import OpportunityOverviewSerializer

class OpportunityOverviewViewSet(viewsets.ModelViewSet):
    queryset = OpportunityOverview.objects.all()
    serializer_class = OpportunityOverviewSerializer


#savedjobscard
# jobapp/views.py

from rest_framework import viewsets
from .models import SavedJobsCard
from .serializers import SavedJobsCardSerializer

class SavedJobsCardViewSet(viewsets.ModelViewSet):
    queryset = SavedJobsCard.objects.all()
    serializer_class = SavedJobsCardSerializer


#employer signup
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import EmployerSerializer

@api_view(["POST"])
def employer_signup(request):
    serializer = EmployerSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"msg": "Employer registered successfully"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


#myprofile
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import JobseekerProfile
from .serializers import JobseekerProfileSerializer

class JobseekerProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile, created = JobseekerProfile.objects.get_or_create(user=request.user)
        serializer = JobseekerProfileSerializer(profile)
        return Response(serializer.data)

    def put(self, request):
        profile, created = JobseekerProfile.objects.get_or_create(user=request.user)
        serializer = JobseekerProfileSerializer(profile, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#notification
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Notification
from .serializers import NotificationSerializer
from django.shortcuts import get_object_or_404

class NotificationListView(APIView):
    def get(self, request, user_id):
        notifications = Notification.objects.filter(user_id=user_id).order_by("-time")
        serializer = NotificationSerializer(notifications, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, user_id):
        Notification.objects.filter(user_id=user_id).delete()
        return Response({"message": "All notifications cleared"}, status=status.HTTP_200_OK)

class MarkAsReadView(APIView):
    def post(self, request, pk):
        notification = get_object_or_404(Notification, id=pk)
        notification.is_new = False
        notification.save()
        return Response({"message": "Marked as read"}, status=status.HTTP_200_OK)

class DeleteNotificationView(APIView):
    def delete(self, request, pk):
        notification = get_object_or_404(Notification, id=pk)
        notification.delete()
        return Response({"message": "Deleted"}, status=status.HTTP_200_OK)

#employer login/jobseeker
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import EmployerLoginSerializer

class EmployerLoginAPIView(APIView):
    def post(self, request):
        serializer = EmployerLoginSerializer(data=request.data)

        if serializer.is_valid():
            return Response(serializer.validated_data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


#employer forget password
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.utils.crypto import get_random_string
from django.conf import settings
from .models import PasswordResetToken

class EmployerForgotPasswordView(APIView):
    def post(self, request):
        email = request.data.get("email")

        if not email:
            return Response({"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "No account found with this email"}, status=status.HTTP_404_NOT_FOUND)

        # Create token
        token = get_random_string(30)
        PasswordResetToken.objects.create(user=user, token=token)

        reset_link = f"http://localhost:3000/Job-portal/employer/login/forgotpassword/createpassword?token={token}"

        # Send email
        send_mail(
            "Employer Password Reset",
            f"Click the link to reset your password: {reset_link}",
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False,
        )

        return Response({"message": "Reset link sent successfully"}, status=status.HTTP_200_OK)

#reset password in forgetpassword
class EmployerResetPasswordView(APIView):
    def post(self, request):
        token = request.data.get("token")
        new_password = request.data.get("new_password")

        if not token or not new_password:
            return Response({"error": "Token and new password required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            reset_obj = PasswordResetToken.objects.get(token=token)
        except PasswordResetToken.DoesNotExist:
            return Response({"error": "Invalid or expired token"}, status=status.HTTP_400_BAD_REQUEST)

        user = reset_obj.user
        user.set_password(new_password)
        user.save()

        # Delete token after use
        reset_obj.delete()

        return Response({"message": "Password reset successfully"}, status=status.HTTP_200_OK)
