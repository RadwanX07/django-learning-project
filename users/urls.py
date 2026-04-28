from django.urls import path
from users.views import sign_up,sign_in,sign_out,home
urlpatterns = [
    path('sign-up/',sign_up,name='sign-up'),
    path('sign-in/',sign_in,name='sign_in'),
    path('sign-out/',sign_out,name='sign_out'),
    path('home/',home,name="home")
]
