from django import forms
from .models import LightFood, HeavyFood, Chapati, Drink

class OrderForm(forms.Form):
    light_food = forms.ModelMultipleChoiceField(
        queryset=LightFood.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Select Light Food"
    )
    heavy_food = forms.ModelMultipleChoiceField(
        queryset=HeavyFood.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Select Heavy Food"
    )
    chapati = forms.ModelMultipleChoiceField(
        queryset=Chapati.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Select Chapati"
    )
    drink = forms.ModelMultipleChoiceField(
        queryset=Drink.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Select Drinks"
    )

    def __init__(self, *args, **kwargs):
        super(OrderForm, self).__init__(*args, **kwargs)

        # Custom label: item_name - ₹price
        for field_name in ['light_food', 'heavy_food', 'chapati', 'drink']:
            field = self.fields.get(field_name)
            if field:
                field.label_from_instance = self.get_item_label

    # Custom method to generate item label
    def get_item_label(self, obj):
        return f"{obj.item_name} - ₹{obj.price}"
