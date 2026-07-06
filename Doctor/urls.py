from django.urls import path
from . import views

urlpatterns=[

    path('',views.doctor_home),

    path('details/',views.doctor_details),

    path('profile/',views.doctor_profile),

    path('contact/',views.doctor_contact),

    path('api/',views.doctor_api),

    path('api/details/',views.doctor_api_details),

    path('api/add/',views.doctor_add),

    path('api/update/',views.doctor_update),

    path('api/delete/',views.doctor_delete),

    path('<int:id>/',views.doctor_id),

    path('<str:name>/',views.doctor_name),
]