# from django.urls import path
# from . import views
# urlpatterns = [
#     path(" ", view=views.home, name='home'),
#     path('admin/', view=views.admin, name='admin'),
#     path('alterpage/',view=views.alterpage,name='alterpage')
# ]

from django.urls import path
from . import views


app_name = 'employee'

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', views.admin, name='admin_page'),
    path('alterpage/', views.alterpage, name='alterpage'),
    path('blog/', views.blog, name='blog'),
    path("post/<int:post_id>/", views.post_page, name="post_page"),
    path('create_employee/', views.create_employee, name='create_employee'),
    path('view_employees/', views.view_employees, name='view_employees'),
    path('edit_employee/<int:employee_id>/', views.edit_employee, name='edit_employee'),
    path('delete_employee/<int:employee_id>/', views.delete_employee, name='delete_employee'),  
    path('login/', views.user_login, name='login'),
    path('logout/',views.user_logout,name='logout')
]