from django import forms
from .models import Post, Profile, Comment

class MultipleImageInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleImageField(forms.ImageField):
    widget = MultipleImageInput

    def clean(self, data, initial=None):
        if not data:
            return []

        single_clean = super().clean

        if isinstance(data, (list, tuple)):
            return [single_clean(image, initial) for image in data]

        return [single_clean(data, initial)]

class PostForm(forms.ModelForm):
    content = forms.CharField(
        max_length=500,
        required=True,
        strip=True,
        widget=forms.Textarea
    )

    images = MultipleImageField(
        required=False,
        label='画像'
    )

    class Meta:
        model = Post
        fields = ['content']


class ProfileForm(forms.ModelForm):
    bio = forms.CharField(
        max_length=300,
        required=False,
        strip=True,
        widget=forms.Textarea
    )

    class Meta:
        model = Profile
        fields = ['bio']

class CommentForm(forms.ModelForm):
    content = forms.CharField(
        max_length=350,
        required=True,
        strip=True,
        widget=forms.Textarea
    )

    class Meta:
        model = Comment
        fields = ['content']