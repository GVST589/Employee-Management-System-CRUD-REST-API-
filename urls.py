from django.urls import path
from . import views
from . import views_auth

urlpatterns = [
    path('', views.employee_list, name="employee_list"),
    path('create/', views.employee_create, name="employee_create"),
    path('update/<int:id>/', views.employee_update, name="employee_update"),
    path('delete/<int:id>/', views.employee_delete, name="employee_delete"),
    
# AUTH
    path('login/', views_auth.login_user, name="login"),
    path('logout/', views_auth.logout_user, name="logout"),
    path('register/', views_auth.register_user, name="register"),


    # API Routes
    path('api/employee/', views.api_employee),
    path('api/add/', views.api_add_employee),
    path('api/update/<int:id>/', views.api_update_employee),
    path('api/delete/<int:id>/', views.api_delete_employee),
]

