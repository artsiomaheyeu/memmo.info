# memmo/forms.py
from django import forms

class MemoForm(forms.Form):
    text = forms.CharField(
        widget=forms.Textarea(attrs={
            "id": "memo-text",
            "rows": 14,
            "placeholder": "Paste or type your message / serial numbers…",
            "autofocus": "autofocus",
            "spellcheck": "false",
            "wrap": "off",
            "class": "mono",
            "autocomplete": "off",
            "autocorrect": "off",
            "autocapitalize": "off",  # важно на телефонах
            "enterkeyhint": "done",   # подсказка на клавише Enter
        }),
        label="",
    )
