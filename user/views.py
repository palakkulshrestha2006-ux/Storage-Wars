from django.shortcuts import render , redirect
from django.http import HttpResponse
import time

from . import models
from myadmin import models as myadmin_models 

#middleware to check session for user routes
def sessioncheckuser_middleware(get_response):
    def middleware(request):
        if request.path=='/user/' or request.path=='/user/viewcategory/' :
            if request.session['sunm']==None or request.session['srole']!="user":
                response = redirect('/login/')
            else:
                response = get_response(request)
        else:
            response = get_response(request)
        return response
    return middleware

# Create your views here.
def userhome(request):
 return render(request,"userhome.html",{"sunm":request.session["sunm"]})

def viewcategory(request):
 clist=myadmin_models.Category.objects.all()    
 return render(request,"viewcategory.html",{"clist":clist,"sunm":request.session["sunm"]})

def funds(request):
 paypalURL="https://www.sandbox.paypal.com/cgi-bin/webscr"
 paypalID="sb-sycyn37372310@business.example.com"
 amt=100
 return render(request,"funds.html",{"sunm":request.session["sunm"],"paypalURL":paypalURL,"paypalID":paypalID,"amt":100})

def payment(request):
	uid=request.GET.get("uid")
	amt=request.GET.get("amt")
	p=models.Funds(uid=uid,amt=int(amt),info=time.asctime())
	p.save()
	return redirect("/user/success/")

def success(request):
	return render(request,"success.html",{"sunm":request.session["sunm"]})

def cancel(request):
	return render(request,"cancel.html",{"sunm":request.session["sunm"]})