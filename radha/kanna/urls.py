from django . urls import path
from . import views

urlpatterns = [
    path('',views.radhe,name='radhe'),
    path('my/',views.mohan,name='krishna')
]