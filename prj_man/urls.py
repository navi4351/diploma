"""
URL configuration for prj_man project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path, include
from projects import views

urlpatterns = [
    path("", views.index),

    path("createp/", views.createp),
    path("createp/create/", views.create),
    path("delete/<int:id>", views.delete),
    path('<int:pk>', views.ProjectDetailView.as_view(), name='projects-detail'),
    path("admin/", admin.site.urls)
]