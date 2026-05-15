from django.contrib import admin
# Assurez-vous d'importer les 7 classes requises
from .models import Course, Lesson, Instructor, Learner, Question, Choice, Submission

# 1. Les classes Inline (Pour éditer les choix dans la page des questions, etc.)
class ChoiceInline(admin.StackedInline):
    model = Choice
    extra = 2

class QuestionInline(admin.StackedInline):
    model = Question
    extra = 2

class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 5

# 2. Les classes Admin (Pour personnaliser l'affichage dans le panel)
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ['content']

class CourseAdmin(admin.ModelAdmin):
    inlines = [LessonInline, QuestionInline] # Permet d'ajouter des leçons et des questions directement depuis le cours
    list_display = ('name', 'pub_date')
    list_filter = ['pub_date']
    search_fields = ['name', 'description']

class LessonAdmin(admin.ModelAdmin):
    list_display = ['title']

# 3. L'enregistrement des modèles
admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Instructor)
admin.site.register(Learner)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)