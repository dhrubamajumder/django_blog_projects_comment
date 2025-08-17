from django.shortcuts import render, redirect
from .models import Tweet, Comment
from .forms import TweetForm, UserRegistrationForm, CommentForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm


def index(request):
    return render(request, 'auths/index.html')

def tweet_list(request):
    tweets = Tweet.objects.all()
    form = CommentForm()
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            tweet_id = request.POST.get("tweet_id")
            tweet = get_object_or_404(Tweet, id=tweet_id)
            comment = form.save(commit=False)
            comment.user = request.user
            comment.tweet = tweet
            comment.save()
            return redirect('tweet_list')   
    return render(request, "auths/home.html", {"tweets": tweets, "form": form}) 

#------------------- Tweet Create -------------------------
@login_required
def tweet_create(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('tweet_list')
    else:
        form = TweetForm()
    return render(request, 'auths/forms.html', {'form':form})

# ----------- Tweet ---- Edit ------------------
@login_required
def tweet_edit(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user = request.user)
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES, instance=tweet)
        if form.is_valid():
            tweet=form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('tweet_list')
    else:
        form = TweetForm(instance=tweet)
    return render(request, 'auths/forms.html', {'form':form}) 

#  -----------------   Tweet ----  Delete ------------------
@login_required
def tweet_delete(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user=request.user)
    if request.method== 'POST':
        tweet.delete()
        return redirect('tweet_list')
    
# -------------    Register Form   ------------------
def registration_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'auths/registration.html', {'form':form})

#  ---------------   Login Form  --------------------
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data = request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('tweet_list')
    else:
        form = AuthenticationForm()
    return render(request, 'auths/login.html', {'form':form})

#  -----------------   Logout ---------------------
def logout_view(request):
    logout(request)
    return redirect('tweet_list')



@login_required
def comment_edit(request, id):
    comment = get_object_or_404(Comment, id=id, user=request.user)  
    if request.method == "POST":
        form = CommentForm(request.POST, instance=comment)
        if form.is_valid():
            form.save()
            return redirect("tweet_list")   
    else:
        form = CommentForm(instance=comment)
    return render(request, 'auths/comment_edit.html', {"form": form})


@login_required
def comment_delete(request, id):
    comment = get_object_or_404(Comment, id=id, user=request.user)  
    if request.method == "POST":
        comment.delete()
        return redirect("tweet_list")