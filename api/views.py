from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from project.models import Project
from project.serializers import ProjectSerializers


class ProjectModelViewSet(ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializers
    permission_classes = (IsAuthenticated,)
    pagination_class = None

    def get_queryset(self):
        queryset = super(ProjectModelViewSet, self).get_queryset()
        return queryset.filter(owner=self.request.owner)

    def create(self, request, *args, **kwargs):
        owner = request.data['owner']



