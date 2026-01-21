from rest_framework import generics
from .models import Student, SQLTask, Submission
from .serializers import StudentSerializer, SQLTaskSerializer, SubmissionSerializer

from rest_framework.response import Response
from rest_framework.views import APIView
from .utils import calculate_competence


class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class SQLTaskListCreateView(generics.ListCreateAPIView):
    queryset = SQLTask.objects.all()
    serializer_class = SQLTaskSerializer


class SubmissionCreateView(generics.CreateAPIView):
    queryset = Submission.objects.all()
    serializer_class = SubmissionSerializer
class CompetenceView(APIView):
    def get(self, request, student_id):
        submissions = Submission.objects.filter(student_id=student_id)
        competence = calculate_competence(submissions)
        return Response({
            "student_id": student_id,
            "competence_score": competence
        })