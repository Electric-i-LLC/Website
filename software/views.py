from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import InquiryForm

def home(request):
    if request.method == 'POST':
        form = InquiryForm(request.POST)

        # Check if the form is valid
        #if not form.is_valid():
        #    print(form.errors)  # This will print the error details in your console
        #    messages.error(request, 'There was an error with your submission. Please try again.')
        if form.is_valid():
            form.save()  # Save the form data

            # Flash success message for the right type
            if form.cleaned_data['inquiry_type'] == 'individual':
                user_name = form.cleaned_data['full_name']  # Use full name for individuals
                messages.success(request, f'Thank you for your inquiry, {user_name}! We will get back to you shortly.')
            elif form.cleaned_data['inquiry_type'] == 'business':
                user_name = form.cleaned_data['business_name']  # Use business name for businesses
                messages.success(request, f'Thank you for your inquiry, {user_name}! We will get back to you shortly.')

            return redirect('software-home')  # Redirect to avoid re-posting the form on refresh
        #else:
        #    messages.error(request, 'There was an error with your submission. Please try again.')

    else:
        form = InquiryForm()  # Instantiate a new form for GET request

    return render(request, 'software/home.html', {'form': form})



def terms_of_service(request):
    return render(request, 'software/terms-of-service.html')

def privacy_policy(request):
    return render(request, 'software/privacy-policy.html')