from django.urls import path
from . import views

urlpatterns=[

    path('',views.patient_home),

    path('details/',views.patient_details),

    path('report/',views.patient_report),

    path('bill/',views.patient_bill),

    path('api/',views.patient_api),

    path('api/details/',views.patient_api_details),

    path('api/add/',views.patient_add),

    path('api/update/',views.patient_update),

    path('api/delete/',views.patient_delete),

    path('<int:id>/',views.patient_id),

    path('<str:name>/',views.patient_name),
]