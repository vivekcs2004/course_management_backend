from rest_framework import serializers

class CourseSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    title = serializers.CharField()

    duration = serializers.CharField()

    fee = serializers.IntegerField()

    level = serializers.CharField()

    