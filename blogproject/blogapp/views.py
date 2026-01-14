from django.shortcuts import render,redirect
from django.views import View
from.forms import UserRegisterForm,UserLoginForm,BlogCreateForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from blogapp.models import Blog
from django.contrib import messages
from django.http import HttpResponse



# Create your views here.
class UserRegisterView(View):
    def get(self,request):
        form=UserRegisterForm()
        return render(request,"register.html",{"form":form})
    def post(self,request):
         form=UserRegisterForm(request.POST)
         if form.is_valid():
              User.objects.create_user(**form.cleaned_data)
              return redirect("login_view")
     #     else:
     #          return redirect("register_view")

   
    

class UserLoginView(View):
    def get(self,request):
        form=UserLoginForm
        return render(request,"login.html",{"form":form})
        
    def post(self,request):
            username=request.POST.get("username")
            password=request.POST.get("password")
            usertypes=request.POST.get("usertype")
            res=authenticate(request,username=username,password=password)
            if res:
                 login(request,res)

                 if usertypes=="Reader":
                    blogs=Blog.objects.all()

                    messages.success(request,"login successful")
                    return redirect("home_view")
                 
                 else:
                      blogs=Blog.objects.filter(user=request.user)
                      messages.success(request,"writer.html",{"blogs":blogs})
                      return redirect("writer_view")

            else:
                 messages.warning(request,"invalid username or password")
                 return redirect("login_view")
            
class BlogListView(View):
    def get(self,request):
     blogs=Blog.objects.filter(user=request.user)
     return render(request,"writer.html",{'blogs':blogs})
            

class BlogCreateView(View):
     def get(self,request):
          create_form=BlogCreateForm()
          return render(request,"createblog.html",{'create_form':create_form})
     
     def post(self,request):
          create_form=BlogCreateForm(request.POST,request.FILES)
          if create_form.is_valid():
               blog=create_form.save(commit=False)
               blog.user=request.user
               blog.save()
               messages.success(request,"create successfull")
          return redirect("writer_view")
          # return render(request,"createblog.html",{"create_form":create_form})


class HomeView(View):
    def get(self,request):
        if not request.user.is_authenticated:
          messages.warning(request,"Please login to view the blogs")
          return redirect("login_view")
        else:
          blogs=Blog.objects.all()
          return render(request,"home.html",{'blogs':blogs})
    


class DeleteBlog(View):
     def get(self,request,**kwargs):
          blogs_id=kwargs.get("id")
          blogs=Blog.objects.get(id=blogs_id)
          blogs.delete()
          messages.warning(request,"deleted successfully")
          return redirect("writer_view")


class EditBlog(View):
    def get(self, request, **kwargs):
        blog_id = kwargs.get('id')
        blog = Blog.objects.get(id=blog_id, user=request.user)
        form = BlogCreateForm(instance=blog)
        return render(request, "editblog.html", {"form": form})

    def post(self, request, **kwargs):
        blog_id = kwargs.get('id')
        blog = Blog.objects.get(id=blog_id, user=request.user)
        form = BlogCreateForm(request.POST, instance=blog)
        if form.is_valid():
            form.save()
            messages.success(request, "Blog edited successfully!")
            return redirect("writer_view")
        else:
            messages.warning(request, "Edit failed, please check the form.")
            return render(request, "editblog.html", {"form": form})




class WriterView(View):
     def get(self,request,**kwargs):
          blogs=Blog.objects.filter(user=request.user)
          return render(request,"writer.html",{'blogs':blogs})