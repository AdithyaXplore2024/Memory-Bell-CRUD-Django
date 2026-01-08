"""
URL configuration for MemoryBell project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
#importing the necessary modules
from django.contrib import admin
#importing the path and include functions
from django.urls import path, include

# from conf import settings.py
from django.conf import settings
# importing conf.urls from static
from django.conf.urls.static import static

# Import auth_views and views
from django.contrib.auth import views as auth_views
from A_Reminder import views

#defining the URL patterns
urlpatterns = [
    path('admin/', admin.site.urls),
    # Existing routes...
    path('login/', auth_views.LoginView.as_view(template_name='A_Reminder/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('signup/', views.signup, name='signup'),
    #registering the A_Reminder app urls in project
    path('', include('A_Reminder.urls'))
]
#appending the static URL patterns to the urlpatterns
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

