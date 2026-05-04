from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.

def home(request,*args,**kwargs):
    
    return HttpResponse(
                        '<h1>This is Home Page</h1>'
                        )
    
def about(request,*args,**kwargs):
    
    return HttpResponse(
                        '<h1>This is About Page</h1>'
                        )
    
def contact(request,*args,**kwargs):
    
    return HttpResponse(
                        '<h1>This is Contact Page</h1>'
                        )
    
def personal(request,*args,**kwargs):
    
    name = 'Abhijith'
    
    place = 'Alappuzha'
    
    return HttpResponse(
                        f'''
                        <h1>Personal Details</h1>
                        
                        <p>Name :  {name}</p>
                        
                        <p>Place :  {place}</p>
                                                
                        '''
                        )
