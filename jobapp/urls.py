from django.urls import path
from .views import ChoiceInfoListView
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework import routers
from .views import JobViewSet,JoblistingcardViewSet,CompanyViewSet,RegisterAPIView,JobseekerLoginView,ForgotPasswordView
from .views import ResetPasswordView,JCompaniesListAPI,JMainSectionSearchView,JobsByCompanyViewSet,AppliedJobscardViewSet
from .views import JobstabListView,get_saved_jobs, get_applied_jobs,OpportunityList,OpportunitiesCardViewSet,OpportunityOverviewViewSet
from .views import SavedJobsCardViewSet,employer_signup,JobseekerProfileView,EmployerLoginAPIView,EmployerForgotPasswordView, EmployerResetPasswordView
from .views import NotificationListView, MarkAsReadView, DeleteNotificationView
from . import views 
from rest_framework.authtoken.views import obtain_auth_token

router = DefaultRouter()
router.register(r'jobs', JobViewSet, basename='job')
router.register(r'joblistingcards', JoblistingcardViewSet, basename='joblistingcard')
router.register(r'companies', CompanyViewSet, basename='company')
router.register(r'jobsbycompany', JobsByCompanyViewSet)
router.register(r'opportunitiescard', OpportunitiesCardViewSet, basename='opportunitiescard')
router.register(r'opportunityoverview', OpportunityOverviewViewSet, basename='opportunityoverview')
router.register(r'savedjobscard', SavedJobsCardViewSet)
router.register(r'appliedjobscard', AppliedJobscardViewSet, basename='appliedjobscard')

urlpatterns = [
    path('choices/', ChoiceInfoListView.as_view(), name='choice-list'),
    path('', include(router.urls)),
    path('mainsection/', views.mainsection_list, name='mainsection-list'),
    path('newsletter/subscribe/', views.newsletter_subscribe, name='newsletter-subscribe'),
    path('auth/register/', RegisterAPIView.as_view(), name='register'),
    path('auth/login/', obtain_auth_token, name='api_token_auth'),
    path('jobseeker/login/', JobseekerLoginView.as_view(), name='jobseeker-login'),
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset-password'),
    path("profile/", JobseekerProfileView.as_view(), name="jobseeker-profile"),
    path('list/', JCompaniesListAPI.as_view(), name='companies-list'),
    path('Jmainsection/search/', JMainSectionSearchView.as_view(), name='mainsection-search'),
    path("jobstab/", JobstabListView.as_view(), name="jobstab-list"),
    path('saved-jobs/', get_saved_jobs),
    path('applied-jobs/', get_applied_jobs),
    path('opportunities/', OpportunityList.as_view(), name='opportunity-list'),
    path("employer/signup/", employer_signup),
    path("notifications/<int:user_id>/", NotificationListView.as_view()),
    path("notifications/<int:pk>/mark-read/", MarkAsReadView.as_view()),
    path("notifications/<int:pk>/delete/", DeleteNotificationView.as_view()),
    path("employer/login/", EmployerLoginAPIView.as_view(), name="employer-login"),
    path("employer/forgot-password/", EmployerForgotPasswordView.as_view(), name="employer-forgot-password"),
    path("employer/reset-password/", EmployerResetPasswordView.as_view(), name="employer-reset-password"),
]

