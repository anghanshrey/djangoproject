from django.http import HttpResponse
from django.shortcuts import render

def homepage(request):
    data={
        'title':'title',
        'bdata': 'Welcome to wscubeteh',
        'Clist':['PHP','java','Django'],
        'student_details':[
            {'name':'pradeep','phone':96019683013},
            {'name':'testing','phone':9601785624}
        ]
    }
    return render(request,"index.html",data)

def aboutUs(request):
    return render(request,"about.html")
    

def course(request):
    return HttpResponse("<b>welcome to BCA</b>")


def courseDetails(request, courseid):
    return HttpResponse(courseid)