from django.contrib import admin
from django.urls import path, include
from accounts import views as account_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', account_views.dashboard, name='index'),
    path('login/', account_views.login_view, name='login'),
    path('logout/', account_views.logout_view, name='logout'),
    path('edit-profile/', account_views.edit_profile, name='edit_profile'),

    path('accounts/', include('accounts.urls')),
    path('departments/', include('departments.urls')),
    path('patients/', include('patients.urls')),
    path('admissions/', include('admissions.urls')),
    path('consultations/', include('consultations.urls')),
    path('billing/', include('billing.urls')),
    path('inventory/', include('inventory.urls')),
]
