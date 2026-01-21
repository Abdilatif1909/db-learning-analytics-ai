from rest_framework import serializers
from .models import Student, SQLTask, Submission

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"
class SQLTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = SQLTask
        fields = "__all__"


class SubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Submission
        fields = "__all__"