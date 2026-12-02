from django.urls import path

from . import views


urlpatterns = [

    path(
        'employees/',
        views.EmployeeListCreateView.as_view()
    ),

    path(
        'employees/<int:id>/',
        views.EmployeeRetrieveUpdateDestroyView.as_view()
    ),

]