from .models import Project
from rest_framework import viewsets, permissions
from .serializers import ProjectSerializer

class ProjectViewset(viewsets.ModelViewSet):
    #consultar todos los datos de una tabla
    queryset = Project.objects.all()
    #permiso para que cualquier usuario pueda acceder al servidor
    permission_classes = [permissions.AllowAny]
    # y le vamos a decir a partir de que serializer esta trabajando estos datos
    serializer_class = ProjectSerializer
