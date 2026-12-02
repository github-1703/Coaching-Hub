from rest_framework.routers import DefaultRouter
from .views import(
    GradeViewSet,
    SubjectViewSet,
    BatchViewSet,
    EnrollmentViewSet   
)

router = DefaultRouter()
router.register('grades',GradeViewSet,basename='grade')
router.register('subjects',SubjectViewSet,basename='subject')
router.register('batches',BatchViewSet,basename='batch')
router.register('enrollments',EnrollmentViewSet,basename='enrollment')

urlpatterns = router.urls