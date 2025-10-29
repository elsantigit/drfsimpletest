#rest_framework nos da un modulo especial que nos ayuda a crear todas las rutas básicas o lo conoce como el CRUD de estos datos
from rest_framework import routers
from .api import ProjectViewset

router = routers.DefaultRouter()

#creamos la ruta
router.register('api/projects', ProjectViewset, 'projects')

# esas rutas son creadas con router pero igualmente tenemos que exportarlas con un urlpatterns
urlpatterns = router.urls