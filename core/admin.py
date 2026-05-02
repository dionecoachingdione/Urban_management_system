from django.contrib import admin
from .models import ChatbotFAQ
# Register your models here.
from .models import MasterPlan, Feedback
from .models import MasterPlan, Feedback, SiteInfo,FAQEmbedding
from .models import MasterPlan, Feedback, FeedbackReply, LeadershipDecision, PopularProblem, ProblemLike

admin.site.register(MasterPlan)
admin.site.register(Feedback)
admin.site.register(SiteInfo)
admin.site.register(FeedbackReply)
admin.site.register(LeadershipDecision)
admin.site.register(PopularProblem)
admin.site.register(ProblemLike)
admin.site.register(ChatbotFAQ)
admin.site.register(FAQEmbedding)