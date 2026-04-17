#####################################################################
# This middleware will record and log the time taken by a request to execute.

# import time module 
import time 

# define middleware class
class TimingMiddleware:
    # define the special __init__() 
    # takes an argument - get_response
    def __init__(self , get_response):
        # This method initializes the middleware and receives get_response, which is a callable that will be used to process requests. 
        # You can perform one-time setup here if needed...
        # set the get_response data member 
        self.get_response = get_response 
    
    # define the special __call__()
    # takes an incoming HTTP request as an argument
    def __call__(self , request):
        # This method is called for each incoming request. 
        # Code executed on each request before the view (or next middleware) is called.
        # Record the start time 
        start_time = time.time()  
        
        # Call the next middleware or view 
        response = self.get_response(request)
        
        # Code executed on each response after the view is called. 
        # Calculate the duration 
        duration = time.time() - start_time   
        print(f"Request took {duration} seconds")  # Log the duration 
 
        # Return the response 
        return response 
#####################################################################

# Create a new middleware class that will check the user's last activity and 
# log them out if they have been inactive for a specified period

# import modules 
# timezone: provides utilities for working with time zones and helps in 
# getting the current time. 
from django.utils import timezone
# logout: This function is used to log out a user from the session. 
from django.contrib.auth import logout 
# settings: This module allows access to Django's settings 
from django.conf import settings
# import datetime 
import datetime

# define middleware class 
class InactivityLogoutMiddleware:
    # define the special __init__() 
    # takes an argument - get_response
    def __init__(self , get_response):
        # set the get_response data member 
        self.get_response = get_response
    
    # define the special __call__()
    # takes an incoming HTTP request as an argument
    def __call__(self , request):
        # This method will be executed for each request that comes through the middleware. 
        # check if the current user is authenticated 
        if request.user.is_authenticated: 
            # current user is authenticated 
            # retrieve the timestamp of the user's last activity from the session 
            # If there is no such entry (i.e., it's their first request), it defaults to the current time  
            last_activity_str = request.session.get('last_activity', timezone.now().isoformat())
            # convert string back to datetime 
            last_activity = datetime.datetime.fromisoformat(last_activity_str)
            # Calculate Inactivity Duration 
            inactivity_duration = (timezone.now() - last_activity).total_seconds()
            
            # Check Inactivity Against Timeout 
            if inactivity_duration > settings.SESSION_COOKIE_AGE: 
                # the current user has been inactive beyond the allowed duration
                # Log out the user after inactivity timeout 
                logout(request)   
            else:
                # current user has been active within the allowed time
                # update their last activity timestamp in the session with the current time 
                request.session['last_activity'] = timezone.now().isoformat()
        # Return the response 
        return self.get_response(request) 
####################################################################################################