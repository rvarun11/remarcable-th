from django import forms

from .models import Category, Tag


class ProductSearchForm(forms.Form):
    """The search and filter controls. Every field is optional."""

    q = forms.CharField(required=False, label='Search description')
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label='All categories',
    )
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )
