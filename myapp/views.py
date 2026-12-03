from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import Group,User
from django.contrib.auth.hashers import make_password
from django.contrib import messages
from transformers import BertTokenizer, BertModel
import torch
import joblib

# Create your views here.
from myapp.models import user_table, spam_msg_table

model = joblib.load('sentiment_model.pkl')
encoder = joblib.load('sentiment_encoder.pkl')

tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
bert = BertModel.from_pretrained('bert-base-uncased')

def get_embeddings(texts):
    if isinstance(texts, str):
        texts = [texts]

    inputs=tokenizer(
        list(texts),
        padding=True,
        truncation=True,
        return_tensors='pt'

    )

    with torch.no_grad():
        outputs=bert(**inputs)

    embeddings=outputs.last_hidden_state[:,0,:]

    return embeddings.numpy()


def login_page(request):
    return render(request,'login_page.html')

def login_post(request):
    username=request.POST['uname']
    password=request.POST['pwrd']
    user=authenticate(request,username=username,password=password)
    if user is not None:
        login(request, user)
        if user.groups.filter(name="admin").exists():
            return redirect('/myapp/admin_home/')
        elif user.groups.filter(name="user").exists():
            return redirect('/myapp/user_home/')
        else:
            messages.error(request,"User Profile is not found")
            return redirect('/myapp/login_page/')
    else:
        messages.error(request,"Invalid username or password")
        return redirect('/myapp/login_page/')


def admin_home(request):
    return render(request,'admin/admin_home.html')

def user_home(request):
    return render(request,'user/user_home.html')

def user_register(request):
    return render(request,'user/user_register.html')

def user_register_post(request):
    a=request.POST['name']
    b=request.POST['age']
    c=request.POST['phoneno']
    uname=request.POST['uname']
    pwrd=request.POST['pwrd']
    if User.objects.filter(username=uname).exists():
        messages.warning(request, 'username is already registered')
        return redirect('/myapp/user_register/')
    u = User.objects.create(username=uname, password=make_password(pwrd))
    group = Group.objects.get(name='user')
    u.groups.add(group)
    u.save()
    e = user_table()
    e.name = a
    e.age = b
    e.phoneno = c
    e.LOGIN = u
    e.save()
    return redirect('/myapp/login_page/')


def spam_msg(request):
    return render(request,'user/spam_msg.html')

def spam_msg_post(request):
    a=request.POST['msg']
    new_msg=get_embeddings(a)

    prediction=model.predict(new_msg)

    og_prediction=encoder.inverse_transform(prediction)[0]

    b=spam_msg_table()
    b.msg=a
    b.result=og_prediction
    u = user_table.objects.get(LOGIN=request.user)
    b.USER = u
    b.save()
    return redirect('/myapp/view_result/')

def view_result(request):
    a=spam_msg_table.objects.filter(USER__LOGIN=request.user)
    return render(request,'user/view_result.html',{'data':a})

def view_users(request):
    a=user_table.objects.all()
    return render(request,'admin/view_users.html',{'data':a})


def admin_view_results(request):
    a=spam_msg_table.objects.all()
    return render(request,'admin/admin_view_results.html',{'data':a})


