# forms.py
from django import forms
from .models import Inquiry

class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ['inquiry_type', 'full_name', 'email', 'project_details', 'estimated_budget', 'business_name']
    
    # Inquiry type will be a hidden field set by the tab in your template
    inquiry_type = forms.ChoiceField(choices=[('individual', 'Individual'), ('business', 'Business')], required=True)
    business_name = forms.CharField(required=False)  # Initially not required

    def clean(self):
        cleaned_data = super().clean()
        inquiry_type = cleaned_data.get('inquiry_type')
        business_name = cleaned_data.get('business_name')

        # Validate business_name only when inquiry_type is "business"
        if inquiry_type == 'business' and not business_name:
            self.add_error('business_name', 'Business name is required for business inquiries.')

        return cleaned_data