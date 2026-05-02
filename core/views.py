from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import MasterPlan, Feedback
from .forms import FeedbackForm
from .models import Feedback, FeedbackReply
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import PopularProblem, ProblemLike
from django.contrib.auth.decorators import login_required
from .models import Profile
from .forms import ProfileForm
from .models import ChatbotFAQ
import json
from django.core.serializers.json import DjangoJSONEncoder
from .models import LeadershipDecision, MasterPlan
from .models import PopularProblem, MasterPlan  # <-- Make sure this line is present
from django.shortcuts import render, get_object_or_404
from .models import LeadershipDecision
from .forms import RegisterForm
from .faq_utils import train_sklearn_model, faq_vectors, FAQ_ANSWERS
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import MasterPlan, PopularProblem, ChatbotFAQ
from .forms import FeedbackForm
from .faq_utils import train_sklearn_model
from .faq_utils import train_sklearn_model

@csrf_exempt
def chatbot_match_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_question = data.get('question', '').strip()
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

        if not user_question:
            return JsonResponse({'matched_answer': "Please ask a valid question."})

        # Transform user question into TF-IDF vector
        user_vec = vectorizer.transform([user_question])
        scores = cosine_similarity(user_vec, faq_vectors).flatten()

        # Find best match
        best_index = int(np.argmax(scores))
        best_score = float(scores[best_index])

        # Set threshold for confidence
        if best_score > 0.2:
            return JsonResponse({
                'matched_answer': FAQ_ANSWERS[best_index],
                'confidence': best_score
            })
        else:
            return JsonResponse({
                'matched_answer': "I'm still learning. Please rephrase or ask another question.",
                'confidence': best_score
            })
    return JsonResponse({'error': 'Invalid request'}, status=400)



@login_required
def submit_feedback(request, plan_id):
    plan = get_object_or_404(MasterPlan, id=plan_id)
    
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.plan = plan
            feedback.save()
            return redirect('plan_detail', plan_id=plan_id)
    else:
        form = FeedbackForm()

    return render(request, 'submit_feedback.html', {'form': form, 'plan': plan})




def load_sklearn_model(request):
    train_sklearn_model()
    return redirect('home')

def decision_list(request):
    decisions = LeadershipDecision.objects.all().order_by('-posted_at')
    return render(request, 'decision_list.html', {'decisions': decisions})

def decision_detail(request, decision_id):
    decision = get_object_or_404(LeadershipDecision, id=decision_id)
    return render(request, 'decision_detail.html', {'decision': decision})

def home_view(request):
    train_sklearn_model()  # Call once per request or during app startup
    faqs = ChatbotFAQ.objects.all()
    return render(request, 'home.html', {'faqs': faqs})


def home_view(request):
    faqs = ChatbotFAQ.objects.all()
    return render(request, 'home.html', {'faqs': faqs})

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            Profile.objects.get_or_create(user=user)
            messages.success(request, "Registration successful.")
            return redirect('login')
        else:
            messages.error(request, "Unsuccessful registration.")
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid form submission.")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')


def home_view(request):
    faqs = ChatbotFAQ.objects.all()
    return render(request, 'home.html', {'faqs': faqs})

def home_view(request):
    plans = MasterPlan.objects.all()
    return render(request, 'home.html', {'plans': plans})

def feedback_list(request):
    feedbacks = Feedback.objects.filter(user=request.user)
    return render(request, 'feedback_list.html', {'feedbacks': feedbacks})

def submit_feedback(request, plan_id):
    plan = MasterPlan.objects.get(id=plan_id)
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.plan = plan
            feedback.save()
            return redirect('feedback_list')
    else:
        form = FeedbackForm()
    return render(request, 'submit_feedback.html', {'form': form, 'plan': plan})



def reply_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id)
    if not request.user.is_staff:
        return redirect('home')

    if request.method == 'POST':
        reply_text = request.POST.get('reply_text')
        FeedbackReply.objects.update_or_create(
            feedback=feedback,
            defaults={'admin': request.user, 'reply_text': reply_text}
        )
        messages.success(request, "Reply submitted successfully.")
        return redirect('some_page')  # Replace with actual page
    return render(request, 'reply_feedback.html', {'feedback': feedback})


def feedback_list(request):
    feedbacks = Feedback.objects.filter(user=request.user)
    return render(request, 'feedback_list.html', {'feedbacks': feedbacks})


from .models import LeadershipDecision

def plan_detail(request, plan_id):
    plan = get_object_or_404(MasterPlan, id=plan_id)
    decisions = LeadershipDecision.objects.filter(plan=plan)
    return render(request, 'plan_detail.html', {
        'plan': plan,
        'decisions': decisions
    })
    

def post_problem(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        PopularProblem.objects.create(user=request.user, title=title, description=description)
        return redirect('problem_feed')

    return render(request, 'post_problem.html')


def problem_feed(request):
    problems = PopularProblem.objects.all().order_by('-created_at')
    liked_problems = []
    if request.user.is_authenticated:
        liked_problems = list(ProblemLike.objects.filter(user=request.user, like=True).values_list('problem_id', flat=True))
    return render(request, 'problem_feed.html', {
        'problems': problems,
        'liked_problems': liked_problems
    })


def toggle_like(request, problem_id):
    if not request.user.is_authenticated:
        return redirect('login')

    problem = get_object_or_404(PopularProblem, id=problem_id)
    like_obj, created = ProblemLike.objects.get_or_create(
        problem=problem,
        user=request.user,
        defaults={'like': True}
    )

    if not created:
        like_obj.like = not like_obj.like
        like_obj.save()

    return redirect('problem_feed')


@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'profile.html', {'form': form})