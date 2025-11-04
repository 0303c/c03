from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, InheritorViewSet, ProjectViewSet, ResourceViewSet, InteractionViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'inheritors', InheritorViewSet)
router.register(r'projects', ProjectViewSet)
router.register(r'resources', ResourceViewSet)
router.register(r'interactions', InteractionViewSet)

urlpatterns = router.urls
