from django.shortcuts import render,HttpResponse
from django.utils import timezone
from .models import Post
from django.shortcuts import render, get_object_or_404
from .forms import PostForm
from django.shortcuts import redirect
from .forms import SignupForm
from django.contrib import messages
from .models import *
from django.contrib.auth import authenticate, login ,logout
from django.views.decorators.csrf import csrf_exempt
from django.core.exceptions import ObjectDoesNotExist
from django.contrib.auth.decorators import login_required



def post_list(request):
        posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
        return render(request,'blog/post_list.html',{'posts':posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})

def post_new(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog/post_edit.html', {'form': form})

def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/post_edit.html', {'form': form})
@csrf_exempt
def signup_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        print(first_name,'xxxxxxxxxxxx')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        print(email,'email got')
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Check if a user with the provided username already exists
        user = User.objects.filter(email=email)
        
        if user.exists():
            # Display an information message if the username is taken
            messages.info(request, "Username already taken!")
            return redirect('/signup/')
        
        # Create a new User object with the provided information
        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=email,
            email=email
        )
        
        # Set the user's password and save the user object
        user.set_password(password)
        user.save()
        
        # Display an information message indicating successful account creation
        messages.info(request, "Account created Successfully!")
        return redirect('login')
    
    # Render the registration page template (GET request)
    return render(request, 'blog/signup.html')



def login_page(request):
    # Check if the HTTP request method is POST (form submission)
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Check if a user with the provided username exists
        if not User.objects.filter(username=username).exists():
            # Display an error message if the username does not exist
            messages.error(request, 'Invalid Username')
            return redirect('login')
        
        # Authenticate the user with the provided username and password
        user = authenticate(username=username, password=password)
        
        if user is None:
            # Display an error message if authentication fails (invalid password)
            messages.error(request, "Invalid Password")
            return redirect('login')
        else:
            # Log in the user and redirect to the home page upon successful login
            login(request, user)
            return redirect('post_list')
    
    # Render the login page template (GET request)
    return render(request, 'blog/login.html')


def logout_view(request):
    logout(request)
    return redirect('post_list')


def profile_view(request):
    user_obj = User.objects.filter(id=request.user.id).last()
    return render(request, 'blog/profile.html', {"user_obj":user_obj})



@login_required
def edit_profile(request):
    user = request.user  

    if request.method == 'POST':
        # Get the form data from the request
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        # phone_no = request.POST.get('phone_no')
        # state = request.POST.get('state')
        # country = request.POST.get('country')
        # city = request.POST.get('city')
        # profile_image = request.FILES.get('profile_image')

        try:
            user.first_name = first_name
            user.last_name = last_name
            user.email = email
            # user.phone_no = phone_no
            # user.state = state
            # user.country = country
            # user.city = city
            # if profile_image:
            #     user.profile_image = profile_image

            # Save the updated user instance
            user.save()

            # Show success message
            messages.success(request, "Your profile has been updated successfully!")
            return redirect('profile')  # Redirect to the same page to show the updated info

        except ObjectDoesNotExist:
            messages.error(request, "User not found.")
            return redirect('edit_profile')

    # If the method is GET, just render the edit profile form with existing data
    return render(request, 'blog/edit_profile.html', {'user': user})
 




# Create your views here.
