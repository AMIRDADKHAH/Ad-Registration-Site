from django import forms
from ad_app.models import Ad, Message




class AdForm(forms.ModelForm):
    
    class Meta:
        model = Ad
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        allowed_fields = kwargs.pop("list_fields", [])
    
        allowed_fields.extend([
            "title",
            "body",
            "address",
            "image1",
            "image2",
            "image3"
        ])
        
        super().__init__(*args, **kwargs)

        for field in list(self.fields):
            if field not in allowed_fields:
                self.fields.pop(field)
            
        for field_name, field in self.fields.items():
            field.required = True

            if field_name.startswith("image"):
                if field_name != "image1":
                    field.required = False
                continue

            elif isinstance(field.widget, forms.Select):
                field.widget.attrs["class"] = "category-select"

            elif isinstance(field.widget, forms.Textarea):
                field.widget.attrs["class"] = "input-style body-input"

            else:
                field.widget.attrs["class"] = "input-style"



class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ("email", "text")
        widgets = {
            "email": forms.EmailInput(attrs={
                "class": "input-style"
            }),
            "text": forms.Textarea(attrs={
                "class": "input-style body-input"
            })
        }