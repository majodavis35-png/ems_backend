from rest_framework import viewsets, permissions

from .models import DynamicForm
from .serializers import DynamicFormSerializer


class IsAuthenticatedOrReadOnly(permissions.IsAuthenticatedOrReadOnly):
    pass

class DynamicFormViewSet(viewsets.ModelViewSet):
    queryset = DynamicForm.objects.all().order_by('-updated_at')
    serializer_class = DynamicFormSerializer
    permission_classes = [permissions.IsAuthenticated]


from rest_framework import viewsets, permissions
from .models import Employee
from .serializers import EmployeeSerializer
from .filters import filter_employees  # assuming you already have this

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all().order_by('-updated_at')
    serializer_class = EmployeeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        # optional filter by form id
        form_id = self.request.query_params.get('form_id')
        if form_id:
            qs = qs.filter(form_id=form_id)
        qs = filter_employees(qs, self.request.query_params)
        return qs
