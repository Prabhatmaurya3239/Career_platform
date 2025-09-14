from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile
from django import template
register = template.Library()
class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=UserProfile.ROLE_CHOICES, required=True)
    phone = forms.CharField(max_length=15, required=False)
    grade = forms.CharField(max_length=10, required=False, help_text="For students: Class 10 or 12")
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'role', 'phone', 'grade')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            profile = UserProfile.objects.create(
                user=user,
                role=self.cleaned_data['role'],
                phone=self.cleaned_data['phone'],
                grade=self.cleaned_data['grade']
            )
        return user

class AptitudeTestForm(forms.Form):
    
    q1 = forms.ChoiceField(
        label="1. What is 15% of 240?",
        choices=[('36', '36'), ('30', '30'), ('42', '42'), ('24', '24')],
        widget=forms.RadioSelect
    )
    
    q2 = forms.ChoiceField(
        label="2. If a train travels 300km in 4 hours, what is its speed?",
        choices=[('70 km/h', '70 km/h'), ('75 km/h', '75 km/h'), ('80 km/h', '80 km/h'), ('85 km/h', '85 km/h')],
        widget=forms.RadioSelect
    )
    
    
    q3 = forms.ChoiceField(
        label="3. Complete the pattern: 2, 6, 18, 54, ?",
        choices=[('162', '162'), ('108', '108'), ('216', '216'), ('180', '180')],
        widget=forms.RadioSelect
    )
    
    q4 = forms.ChoiceField(
        label="4. If all roses are flowers and some flowers are red, then:",
        choices=[
            ('All roses are red', 'All roses are red'),
            ('Some roses might be red', 'Some roses might be red'),
            ('No roses are red', 'No roses are red'),
            ('All red things are roses', 'All red things are roses')
        ],
        widget=forms.RadioSelect
    )
    
 
    q5 = forms.ChoiceField(
        label="5. What would be the most creative use for a brick?",
        choices=[
            ('Build a wall', 'Build a wall'),
            ('Art sculpture', 'Art sculpture'),
            ('Doorstop', 'Doorstop'),
            ('Musical instrument', 'Musical instrument')
        ],
        widget=forms.RadioSelect
    )
    
    q6 = forms.ChoiceField(
        label="6. Which activity sounds most appealing to you?",
        choices=[
            ('Designing a poster', 'Designing a poster'),
            ('Solving math problems', 'Solving math problems'),
            ('Reading about history', 'Reading about history'),
            ('Conducting experiments', 'Conducting experiments')
        ],
        widget=forms.RadioSelect
    )
    
   
    q7 = forms.ChoiceField(
        label="7. What happens when you mix an acid and a base?",
        choices=[
            ('Neutralization', 'Neutralization'),
            ('Explosion', 'Explosion'),
            ('Nothing', 'Nothing'),
            ('Crystallization', 'Crystallization')
        ],
        widget=forms.RadioSelect
    )
    
    q8 = forms.ChoiceField(
        label="8. Which organ in the human body produces insulin?",
        choices=[('Liver', 'Liver'), ('Pancreas', 'Pancreas'), ('Kidney', 'Kidney'), ('Heart', 'Heart')],
        widget=forms.RadioSelect
    )
    

    q9 = forms.ChoiceField(
        label="9. What does GDP stand for?",
        choices=[
            ('Gross Domestic Product', 'Gross Domestic Product'),
            ('General Development Plan', 'General Development Plan'),
            ('Global Distribution Program', 'Global Distribution Program'),
            ('Government Debt Policy', 'Government Debt Policy')
        ],
        widget=forms.RadioSelect
    )
    
    q10 = forms.ChoiceField(
        label="10. In business, what does ROI mean?",
        choices=[
            ('Return on Investment', 'Return on Investment'),
            ('Rate of Interest', 'Rate of Interest'),
            ('Risk of Investment', 'Risk of Investment'),
            ('Revenue of Industry', 'Revenue of Industry')
        ],
        widget=forms.RadioSelect
    )

class CollegeFinderForm(forms.Form):
    CITY_CHOICES = [
        ('', 'Select City'),
        ('delhi', 'Delhi'),
        ('mumbai', 'Mumbai'),
        ('bangalore', 'Bangalore'),
        ('chennai', 'Chennai'),
        ('pune', 'Pune'),
        ('hyderabad', 'Hyderabad'),
    ]
    
    STREAM_CHOICES = [
        ('', 'Select Stream'),
        ('science', 'Science'),
        ('arts', 'Arts'),
        ('commerce', 'Commerce'),
    ]
    
    city = forms.ChoiceField(choices=CITY_CHOICES, required=False)
    stream = forms.ChoiceField(choices=STREAM_CHOICES, required=False)