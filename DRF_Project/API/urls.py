from django.urls import path,include
from . import views
urlpatterns = [
   
    path('student/',views.student),
    path('student/<int:pk>/',views.studentget)
]