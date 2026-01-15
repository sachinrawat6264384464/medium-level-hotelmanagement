from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from cafe.views import home, order_view, confirm_order

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('order/', order_view, name='order'),
    path('confirm/', confirm_order, name='confirm_order'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),  # optional logout
]
