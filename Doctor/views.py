from django.shortcuts import render
from django.http import JsonResponse, HttpResponse

# Templates

def doctor_home(request):
    return render(request,'doctor.html')

def doctor_details(request):
    return render(request,'doctor_details.html')

def doctor_profile(request):
    return render(request,'doctor_profile.html')

def doctor_contact(request):
    return render(request,'doctor_contact.html')

# Dynamic URLs

def doctor_id(request,id):
    return HttpResponse(f"Doctor ID : {id}")

def doctor_name(request,name):
    return HttpResponse(f"Doctor Name : {name}")

# APIs

def doctor_api(request):
    return JsonResponse({
        "message":"Welcome to Doctor API"
    })

def doctor_api_details(request):
    return JsonResponse({
        "doctor_id":"D101",
        "doctor_name":"Dr. Ramesh Kumar",
        "specialization":"Cardiologist",
        "experience":"12 Years",
        "hospital":"City Hospital"
    })

def doctor_add(request):
    if request.method=="POST":
        return JsonResponse({"message":"Doctor Added Successfully"})
    return JsonResponse({"error":"POST Method Required"})

def doctor_update(request):
    if request.method=="PUT":
        return JsonResponse({"message":"Doctor Updated Successfully"})
    return JsonResponse({"error":"PUT Method Required"})

def doctor_delete(request):
    if request.method=="DELETE":
        return JsonResponse({"message":"Doctor Deleted Successfully"})
    return JsonResponse({"error":"DELETE Method Required"})