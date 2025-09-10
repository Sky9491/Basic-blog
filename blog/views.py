from django.shortcuts import render,get_object_or_404

# Create your views here.
from .models import Post



def post_list(request):

    post_list=Post.objects.all()
    print(post_list)
    
    return render(request,'blog/post_list.html',{'posts':post_list})



def post_details(request,id):
    post=get_object_or_404(Post,id=id)

    return render(request,'blog/post_detail.html',{"post":post})