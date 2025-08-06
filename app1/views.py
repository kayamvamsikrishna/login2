from django.shortcuts import render
from app1.forms import *

from django.http import HttpResponse,HttpResponseRedirect
from django.core.mail import send_mail # send_email ,THIS IS FOR SENDING ONLY ONE MAIL, 
                                    # IF WE WANT TO SEND MULTIPLE MAILS MEANS USE   send_mass_mail 

from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.urls import reverse



def home(request):
        if request.session.get('username'):
            username = request.session.get('username', request.user.username)
            pf= request.user.profile
            pic = pf.profile_pic.url 
            d = {'username': username, 'pic': pic}
            return render(request, 'home.html', d)
        else:
            pic='/media/default.jpg'
            d = {'pic': pic}
            return render(request, 'home.html',d)


def registration(request):
    EUFO=UserForm()#form object1 
    EPFO=ProfileForm()#form object2
    d={'EUFO':EUFO,'EPFO':EPFO}
    if request.method=='POST' and request.FILES: #initially it get false
        NMUFDO=UserForm(request.POST)
        NMPFDO=ProfileForm(request.POST,request.FILES)
        if NMUFDO.is_valid() and NMPFDO.is_valid():
            MUFDO=NMUFDO.save(commit=False)# to convert the data
            pw=NMUFDO.cleaned_data['password']
            MUFDO.set_password(pw) #to encript the data
            MUFDO.save()
            MPFDO=NMPFDO.save(commit=False)
            MPFDO.username=MUFDO
            MPFDO.save()

# SENDING OF MAILS
            
            send_mail('registration',
                       'thank you for registration',
                       'kayamvamsikrishna@gmail.com',
                       [MUFDO.email],
                       fail_silently=False

            )
            login_url = reverse('user_login')
            html = f'''<html>
                            <body><br>
                                    <h6>IF U WANT TO GET LOGIN THEN TAP HERE </h6>
                                <br>
                                <a href="{login_url}">USER LOGIN</a>
                            </body>
                        </html>'''
            return HttpResponse(f'REGISTRATION IS DONE SUCCESSFULLY {html}')
        else:
            registration_url = reverse('registration')
            html = f'''
            <html>
                <body><br>
                         <h6>TRY AGAIN PLEASE TAP HERE </h6>
                        <br>
                    <a href="{registration_url}">REGISTRATION</a>
                </body>
            </html>'''
            return HttpResponse(f'DATA IS INVALID{html}')
    return render(request,'registration.html',d)





def user_login(request):
    if request.method=='POST':
        username=request.POST['un']
        password=request.POST['pw']

        AUO=authenticate(username=username,password=password) #It checks if a user exists with the provided username and password. if TRUE ELSE FALSE
        if AUO and AUO.is_active:#IF TRUE
            login(request,AUO) 
            request.session['username']=username   
            '''
            Manually storing the username in the session dictionary.

            Note: This is not necessary, as request.user is already available once the user is logged in.

            You might use it if you're tracking usernames separately or outside of Django's auth system.
            
            '''
            return HttpResponseRedirect(reverse('home'))
        else:
            login_url = reverse('user_login')
            html = f'''
            <html>
                <body><br>
                         <h6>TRY AGAIN PLEASE TAP HERE </h6>
                        <br>
                    <a href="{login_url}">USER LOGIN</a>
                </body>
            </html>'''
            return HttpResponse(f'Invalid Credentials {html} ')

    return render(request,'user_login.html')


@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('home'))

def reset_password(request):
    if request.method=='POST':
        password=request.POST['password']
        username=request.POST['username']
        LUO=User.objects.filter(username=username)
        if LUO:
            UO=LUO[0]
            UO.set_password(password)
            UO.save()
            send_mail('reset_password',
                       'Successfully reset your password',
                       'kayamvamsikrishna@gmail.com',
                       [UO.email],
                       fail_silently=False

            )
            login_url = reverse('user_login')
            html = f'''
            <html>
                <body><br>
                         <h6>IF U WANT TO GET LOGIN THEN TAP HERE </h6>
                        <br>
                    <a href="{login_url}">USER LOGIN</a>
                </body>
            </html>
            '''
            return HttpResponse(f'SUCCESFULLY MODIFYING THE PASSWORD {html}')
        else:
            login_url = reverse('user_login')
            html = f'''
            <html>
                <body><br>
                         <h6>TRY AGAIN PLEASE TAP HERE </h6>
                        <br>
                    <a href="{login_url}">USER LOGIN</a>
                </body>
            </html>
            '''
            return HttpResponse(f'Username is not validate {html}')
    return render(request,'reset_password.html')