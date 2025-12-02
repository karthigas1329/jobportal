from rest_framework import serializers
from jobapp.models import ChoiceInfo

class ChoiceInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChoiceInfo
        fields = ['id', 'heading', 'description', 'image']

from rest_framework import serializers
from jobapp.models import Job

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = '__all__'

# jobapp/serializers.py
from rest_framework import serializers
from .models import Joblistingcard

class JoblistingcardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Joblistingcard
        fields = '__all__'

# jobapp/serializers.py

from rest_framework import serializers
from .models import MainSection

class MainSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MainSection
        fields = '__all__'


# jobapp/serializers.py
from rest_framework import serializers
from .models import NewsletterSubscriber

class NewsletterSubscriberSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsletterSubscriber
        fields = ['id', 'email', 'subscribed_at']

from rest_framework import serializers
from .models import Company

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = '__all__'

# signup /jobseeker
from django.contrib.auth.models import User
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password", "password2", "first_name", "last_name")
        extra_kwargs = {"first_name": {"required": False}, "last_name": {"required": False}}

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2', None)
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id","username","email","first_name","last_name")


# appliedjobs/serializers.py
from rest_framework import serializers
from .models import AppliedJobscard

class AppliedJobscardSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppliedJobscard
        fields = '__all__'


#companiestab/employer
from rest_framework import serializers
from .models import JCompany

class JCompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = JCompany
        fields = "__all__"

#mainsections
from rest_framework import serializers
from .models import JMainSection

class JMainSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = JMainSection
        fields = '__all__'

#jobsbycompany
from rest_framework import serializers
from .models import JobsByCompany

class JobsByCompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = JobsByCompany
        fields = '__all__'

#jobstab
# jobs/serializers.py
from rest_framework import serializers
from .models import Jobstab

class JobstabSerializer(serializers.ModelSerializer):
    class Meta:
        model = Jobstab
        fields = '__all__'

#savedjobs,appliedjobs

from rest_framework import serializers
from jobapp.models import SAJob, SavedJob, AppliedJobs

class SAJobSerializer(serializers.ModelSerializer):
    class Meta:
        model = SAJob
        fields = "__all__"


class SavedJobSerializer(serializers.ModelSerializer):
    job = JobSerializer()

    class Meta:
        model = SavedJob
        fields = "__all__"


class AppliedJobsSerializer(serializers.ModelSerializer):
    job = JobSerializer()

    class Meta:
        model = AppliedJobs
        fields = "__all__"

#opportunities
# opportunities/serializers.py
from rest_framework import serializers
from jobapp.models import Opportunity

class OpportunitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Opportunity
        fields = '__all__'


#opportunitycard

from rest_framework import serializers
from .models import OpportunitiesCard

class OpportunitiesCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpportunitiesCard
        fields = '__all__'

#opportunityoverview
from rest_framework import serializers
from .models import OpportunityOverview

class OpportunityOverviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpportunityOverview
        fields = "__all__"


#savedjobscard
# jobapp/serializers.py

from rest_framework import serializers
from .models import SavedJobsCard

class SavedJobsCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavedJobsCard
        fields = "__all__"


#employer signup
from rest_framework import serializers
from .models import Employer

class EmployerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employer
        fields = '__all__'


#myprofile
from rest_framework import serializers
from .models import JobseekerProfile

class JobseekerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobseekerProfile
        fields = "__all__"
        read_only_fields = ['user']

#notification
from rest_framework import serializers
from .models import Notification

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = "__all__"


#employer login/jobseeker
from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

class EmployerLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        username = data.get("username")
        password = data.get("password")

        user = authenticate(username=username, password=password)

        if not user:
            raise serializers.ValidationError("Invalid username or password")

        # Generate JWT tokens
        refresh = RefreshToken.for_user(user)

        return {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "username": user.username,
            "company_name": getattr(user, "company_name", "")
        }
