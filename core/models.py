from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
import csv
from django.http import HttpResponse




class ChatbotFAQ(models.Model):
    question = models.TextField()
    answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question[:50]
    
    
class FAQEmbedding(models.Model):
    faq = models.ForeignKey(ChatbotFAQ, on_delete=models.CASCADE)
    embedding = models.TextField()  # Store as JSON string
    updated_at = models.DateTimeField(auto_now=True)
    
    

def export_embeddings_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="faq_embeddings.csv"'

    writer = csv.writer(response)
    writer.writerow(['Question', 'Answer', 'Embedding'])

    for faq in ChatbotFAQ.objects.all():
        writer.writerow([faq.question, faq.answer, faq.embedding])

    return response



    
class MasterPlan(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    document = models.FileField(upload_to='plans/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    plan = models.ForeignKey(MasterPlan, on_delete=models.CASCADE)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback by {self.user.username}"
    
    # New: Site Info Model
class SiteInfo(models.Model):
    site_name = models.CharField("Site Name", max_length=100, default="UrbanVoice")
    logo = models.ImageField("Logo", upload_to='site/', blank=True, null=True)
    profile_picture = models.ImageField("Profile Picture", upload_to='profiles/', blank=True, null=True)
    facebook_url = models.URLField("Facebook URL", blank=True, null=True)
    twitter_url = models.URLField("Twitter/X URL", blank=True, null=True)
    linkedin_url = models.URLField("LinkedIn URL", blank=True, null=True)
    youtube_url = models.URLField("YouTube URL", blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.site_name

    class Meta:
        verbose_name = "Site Information"
        verbose_name_plural = "Site Information"
        
        
        # New: Admin Reply to Feedback
class FeedbackReply(models.Model):
    feedback = models.OneToOneField(Feedback, on_delete=models.CASCADE,related_name='reply_feedback')
    admin = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, limit_choices_to={'is_staff': True})
    reply_text = models.TextField()
    replied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reply to {self.feedback.id}"


# New: Decision from Top Leadership
class LeadershipDecision(models.Model):
    plan = models.ForeignKey(MasterPlan, on_delete=models.CASCADE)
    problem = models.ForeignKey('PopularProblem', on_delete=models.SET_NULL, null=True, blank=True)
    decision_title = models.CharField(max_length=255)
    decision_text = models.TextField()
    decision_file = models.FileField(upload_to='decisions/', blank=True, null=True)
    posted_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.decision_title


# New: User Posts (Popular Problems)
class PopularProblem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


# New: Like/Unlike System
class ProblemLike(models.Model):
    problem = models.ForeignKey(PopularProblem, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    like = models.BooleanField(default=True)  # True = Like, False = Unlike
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('problem', 'user')

    def __str__(self):
        return f"{self.user.username} - {'Like' if self.like else 'Unlike'}"
    
    


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', default='profiles/default.png')

    def __str__(self):
        return self.user.username


# Automatically create Profile when User is created
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()
    
    
    
    