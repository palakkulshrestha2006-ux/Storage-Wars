from django.shortcuts import render , redirect
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage

#To link model
from . import models
from mydjapp import models as mydjapp_models 

#middleware to check session for admin routes
def sessioncheckmyadmin_middleware(get_response):
    def middleware(request):
        if request.path=='/myadmin/' or request.path=='/myadmin/manageusers/' or request.path=='/myadmin/manageuserstatus/' or request.path=='/myadmin/addcategory/' or request.path=='/myadmin/addsubcategory/' or request.path=='/myadmin/epadmin/' or request.path=='/myadmin/cpadmin/':
            if request.session['sunm']==None or request.session['srole']!="admin":
                response = redirect('/login/')
            else:
                response = get_response(request)
        else:
            response = get_response(request)		
        return response	
    return middleware


#Create your views here
def adminhome(request):
 return render(request,"adminhome.html",{"sunm":request.session["sunm"]})

def manageusers(request):    
 users=mydjapp_models.Register.objects.filter(role="user")
 return render(request,"manageusers.html",{"usersDetails":users,"sunm":request.session["sunm"]})

def manageuserstatus(request):
 s=request.GET.get("s")
 regid=int(request.GET.get("regid"))

 if s=="verify":        
  mydjapp_models.Register.objects.filter(regid=regid).update(status=1)
 elif s=="block":
  mydjapp_models.Register.objects.filter(regid=regid).update(status=0)
 else:
  mydjapp_models.Register.objects.filter(regid=regid).delete()           
 return redirect("/myadmin/manageusers/")  

def cpadmin(request):
 if request.method=="GET":        
  return render(request,"cpadmin.html",{"sunm":request.session["sunm"]})
 else:
  email=request.session["sunm"]
  opassword=request.POST.get("opassword")
  npassword=request.POST.get("npassword")
  cnpassword=request.POST.get("cnpassword")  

  data=mydjapp_models.Register.objects.filter(email=email,password=opassword)
  if len(data)>0:  
   if npassword==cnpassword:
    mydjapp_models.Register.objects.filter(email=email).update(password=npassword) 
    msg="Password changes successfully!!!"
   else:
    msg="New & confirm new password mismatch!!!"    
  else:
   msg="Invalid old password , please try again!!!"      
  return render(request,"cpadmin.html",{"output":msg,"sunm":request.session["sunm"]})   

def epadmin(request):
 sunm=request.session["sunm"]  	
 userDetails=mydjapp_models.Register.objects.filter(email=sunm)
 
 m,f="",""
 if userDetails[0].gender=="male":
  m="checked"
 else:
  f="checked"	   	  
 
 if request.method=="GET":	
  return render(request,"epadmin.html",{"sunm":sunm,"userDetails":userDetails[0],"m":m,"f":f})
 else:
  name=request.POST.get("name")
  email=request.POST.get("email")	  
  mobile=request.POST.get("mobile")
  address=request.POST.get("address")
  city=request.POST.get("city")
  gender=request.POST.get("gender")

  mydjapp_models.Register.objects.filter(email=email).update(name=name,mobile=mobile,address=address,gender=gender,city=city)
  
  return redirect("/myadmin/epadmin/") 

def addcategory(request):
    if request.method=="GET":
        return render(request,"addcategory.html",{"output":"","sunm":request.session["sunm"]})
    else:
        catname=request.POST.get("catname")
        caticon=request.FILES["caticon"]
        fs = FileSystemStorage()
        filename = fs.save(caticon.name,caticon)
        p=models.Category(catname=catname,caticonname=filename)
        p.save()
        return render(request,"addcategory.html",{"output":"Category Added Successfully","sunm":request.session["sunm"]})

def addsubcategory(request):
    clist=models.Category.objects.all()
    if request.method=="GET":
        return render(request,"addsubcategory.html",{"output":"","clist":clist,"sunm":request.session["sunm"]})
    else:
        catname=request.POST.get("catname")
        subcatname=request.POST.get("subcatname")
        subcaticon=request.FILES["subcaticon"]
        fs = FileSystemStorage()
        filename = fs.save(subcaticon.name,subcaticon)
        p=models.SubCategory(catname=catname,subcatname=subcatname,subcaticonname=filename)
        p.save()
        return render(request,"addsubcategory.html",{"output":"SubCategory Added Successfully","clist":clist,"sunm":request.session["sunm"]})