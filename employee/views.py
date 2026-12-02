from rest_framework.generics import (ListCreateAPIView,RetrieveUpdateDestroyAPIView)

from rest_framework.permissions import IsAuthenticated

from rest_framework.authentication import TokenAuthentication

from .models import Employee

from .serializers import EmployeeSerializer


class EmployeeListCreateView(ListCreateAPIView):

    queryset = Employee.objects.all()

    serializer_class = EmployeeSerializer

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]


class EmployeeRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):

    lookup_field = 'id'

    queryset = Employee.objects.all()

    serializer_class = EmployeeSerializer

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]