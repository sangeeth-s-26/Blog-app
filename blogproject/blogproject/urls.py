"""
URL configuration for blogproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from django.contrib import admin
from django.urls import path
from blogapp import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("admin/", admin.site.urls),
    path("register",views.UserRegisterView.as_view(),name="register_view"),
    path("",views.UserLoginView.as_view(),name="login_view"),
    path("blogcreate",views.BlogCreateView.as_view(),name="create_view"),
    path("home",views.HomeView.as_view(),name="home_view"),
    path("delete/<int:id>",views.DeleteBlog.as_view(),name="delete_view"),
    path("edit/<int:id>",views.EditBlog.as_view(),name="update_view"),
    path("writer",views.WriterView.as_view(),name="writer_view"),

 ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
