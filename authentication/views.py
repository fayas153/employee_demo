from django.contrib.auth import authenticate

from rest_framework.views import APIView

from rest_framework.response import Response

from rest_framework.permissions import AllowAny

from rest_framework.authtoken.models import Token

from rest_framework import status

from .serializers import UserRegistrationSerializer


class UserRegisterView(APIView):

    authentication_classes = []

    permission_classes = [AllowAny]

    serializer_class = UserRegistrationSerializer

    def post(self, request, *args, **kwargs):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():

            user = serializer.save()

            token, created = Token.objects.get_or_create(user=user)

            data = {
                'message': 'Registration successful',
                'user': serializer.data,
                'token': token.key
            }

            return Response(data, status=201)

        return Response(serializer.errors,status=400)


class LoginView(APIView):

    authentication_classes = []

    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):

        username = request.data.get('username')

        password = request.data.get('password')

        user = authenticate(username=username,password=password)

        if user:

            token, created = Token.objects.get_or_create(user=user)

            data = {
                'message': 'Login successful',
                'token': token.key
            }

            return Response(data,status=200)

        data = {
            'message': 'Invalid username or password'
            }

        return Response(data,status=400)