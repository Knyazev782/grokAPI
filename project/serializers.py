from rest_framework import serializers


from project.models import Project


class ProjectSerializers(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ('name', 'description', 'owner','created_at',)
