from rest_framework import serializers
# desde aqui django va a saber que responder cuando se haga una peticion como POST, GET, etc.
from .models import Project

# Creamos una clase, esto lo que va a convertir un modelo en datos que puedan ser consultados
class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        # Indicamos los campos que queremos que se serialicen
        fields = ('id', 'title', 'description', 'technology', 'created_at')
        #Le decimos que campos son solo de lectura
        read_only_fields = ('created_at', )