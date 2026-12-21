# from django.urls import path
# from . import views
# urlpatterns = [
#     path(" ", view=views.home, name='home'),
#     path('admin/', view=views.admin, name='admin'),
#     path('alterpage/',view=views.alterpage,name='alterpage')
# ]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', views.admin, name='admin_page'),
    path('alterpage/', views.alterpage, name='alterpage'),
    path('blog/', views.blog, name='blog'),
]