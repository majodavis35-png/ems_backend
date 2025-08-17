from rest_framework import serializers
from .models import DynamicForm, Employee

def _index_fields_by_label(fields):
    return {f.get('label'): f for f in fields or []}

class DynamicFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicForm
        fields = ['id', 'name', 'description', 'fields', 'created_at', 'updated_at']
    def validate_fields(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError('fields must be a list.')
        seen = set()
        for f in value:
            if not isinstance(f, dict):
                raise serializers.ValidationError('each field must be an object.')
            label = f.get('label')
            ftype = f.get('type')
            if not label or not isinstance(label, str):
                raise serializers.ValidationError('field label is required.')
            if label in seen:
                raise serializers.ValidationError(f'duplicate field label: {label}')
            seen.add(label)
            if ftype not in ['text','number','date','password','email','boolean']:
                raise serializers.ValidationError(f'unsupported type: {ftype} for {label}')

            if 'required' not in f:
                f['required'] = False
        return value

    def create(self, validated_data):
        user = self.context['request'].user if self.context.get('request') else None
        return DynamicForm.objects.create(created_by=user, **validated_data)

from .models import DynamicForm

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['id', 'form', 'data', 'created_at', 'updated_at']

    def validate(self, attrs):
        form = attrs.get('form') or getattr(self.instance, 'form', None)
        data = attrs.get('data') or {}
        if not form:
            raise serializers.ValidationError('form is required')


        if isinstance(form, int):
            try:
                form = DynamicForm.objects.get(id=form)
            except DynamicForm.DoesNotExist:
                raise serializers.ValidationError('Invalid form id.')

        fields_idx = _index_fields_by_label(form.fields)


        for label, fobj in fields_idx.items():
            if fobj.get('required') and label not in data:
                raise serializers.ValidationError({label: 'This field is required.'})


        cleaned_data = {}
        for label, value in data.items():
            fobj = fields_idx.get(label)
            if not fobj:
                raise serializers.ValidationError({label: 'Unknown field for selected form.'})
            t = fobj.get('type')

            if t == 'number':
                try:
                    cleaned_data[label] = float(value)
                except (ValueError, TypeError):
                    raise serializers.ValidationError({label: 'Must be a number.'})
            elif t == 'boolean':
                if isinstance(value, bool):
                    cleaned_data[label] = value
                elif str(value).lower() in ['true', '1', 'yes']:
                    cleaned_data[label] = True
                elif str(value).lower() in ['false', '0', 'no']:
                    cleaned_data[label] = False
                else:
                    raise serializers.ValidationError({label: 'Must be a boolean.'})
            else:
                cleaned_data[label] = str(value)

        attrs['form'] = form
        attrs['data'] = cleaned_data
        return attrs

