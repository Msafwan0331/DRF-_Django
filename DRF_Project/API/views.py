from .models import students
from .serializers import studentsealizer
from rest_framework.response import Response

from rest_framework import status

from rest_framework.decorators import api_view


# Create your views here.
@api_view(["GET", "POST"])
def student(request):
    if request.method == "GET":
        student = students.objects.all()
        serializer = studentsealizer(student, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "POST":
        serializer = studentsealizer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT","DELETE"])
def studentget(request, pk):
    try:
        std = students.objects.get(pk=pk)
    except students.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        serializer = studentsealizer(std)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = studentsealizer(std, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        std.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    