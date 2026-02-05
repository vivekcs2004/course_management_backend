from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from api.serializers import CourseSerializer
from api.models import Course

class CourseCreateListView(APIView):

    def post(self,request,*args,**kwargs):

        data = request.data

        serializer_instance = CourseSerializer(data=data)

        if serializer_instance.is_valid():

            Course.objects.create(**data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        
    
    def get(self,request,*args,**kwargs):

        qs = Course.objects.all()

        serializer_instance = CourseSerializer(qs,many= True)

        return Response(data=serializer_instance.data)