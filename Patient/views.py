from django.shortcuts import render
from django.http import JsonResponse,HttpResponse

# Templates

def patient_home(request):
    return render(request,'patient.html')

def patient_details(request):
    return render(request,'patient_details.html')

def patient_report(request):
    return render(request,'patient_report.html')

def patient_bill(request):
    return render(request,'patient_bill.html')

# Dynamic URLs

def patient_id(request,id):
    return HttpResponse(f"Patient ID : {id}")

def patient_name(request,name):
    return HttpResponse(f"Patient Name : {name}")

# APIs

def patient_api(request):
    return JsonResponse({
        "message":"Welcome to Patient API"
    })

def patient_api_details(request):
    return JsonResponse({
        "patient_id":"P201",
        "patient_name":"Rahul Sharma",
        "age":28,
        "gender":"Male",
        "disease":"Viral Fever"
    })

def patient_add(request):
    if request.method=="POST":
        return JsonResponse({"message":"Patient Added Successfully"})
    return JsonResponse({"error":"POST Method Required"})

def patient_update(request):
    if request.method=="PUT":
        return JsonResponse({"message":"Patient Updated Successfully"})
    return JsonResponse({"error":"PUT Method Required"})

def patient_delete(request):
    if request.method=="DELETE":
        return JsonResponse({"message":"Patient Deleted Successfully"})
    return JsonResponse({"error":"DELETE Method Required"})