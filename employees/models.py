from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

FIELD_TYPE_CHOICES = [
    ('text', 'Text'),
    ('number', 'Number'),
    ('date', 'Date'),
    ('password', 'Password'),
    ('email', 'Email'),
    ('boolean', 'Boolean'),
]

class DynamicForm(models.Model):
    name = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    fields = models.JSONField(default=list)  # list of dicts: [{id,label,type,required,options?}]
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Employee(models.Model):
    form = models.ForeignKey(DynamicForm, on_delete=models.PROTECT, related_name='employees')
    data = models.JSONField(default=dict)  # {label:value}
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Employee #{self.id} ({self.form.name})"
