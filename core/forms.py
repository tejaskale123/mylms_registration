from django import forms
from .models import Organization, Institute
import re


class OrganizationForm(forms.ModelForm):
    class Meta:
        model = Organization
        fields = '__all__'

    def clean_registration_number(self):
        value = self.cleaned_data['registration_number']
        if not re.match(r'^[A-Za-z0-9\-]+$', value):
            raise forms.ValidationError("Invalid registration number")
        return value


class InstituteForm(forms.ModelForm):
    class Meta:
        model = Institute
        fields = '__all__'

    def clean_mobile(self):
        mobile = self.cleaned_data['mobile']
        if not mobile.isdigit():
            raise forms.ValidationError("Mobile must contain only numbers")
        return mobile

    def clean_pincode(self):
        pincode = self.cleaned_data.get('pincode')
        if pincode and not pincode.isdigit():
            raise forms.ValidationError("Pincode must contain only numbers")
        return pincode