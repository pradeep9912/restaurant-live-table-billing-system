from rest_framework.routers import DefaultRouter
from .views import MenuItemViewSet

router = DefaultRouter()
router.register('', MenuItemViewSet)

urlpatterns = router.urls
