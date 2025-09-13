from django.urls import path
from .views import PublicationCreateListView, PublicationDetailView

urlpatterns = [
	path('publications/', PublicationCreateListView.as_view(), name='publication-list-create'),
	path('publications/<int:pk>', PublicationDetailView.as_view(), name='publication-list-create'),
]

# from rest_framework.routers import DefaultRouter
# from .views import PublicationViewSet

# router = DefaultRouter()
# router.register('careers', PublicationViewSet, 'careers')

# urlpatterns = router.urls
