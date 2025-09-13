from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import get_object_or_404
from rest_framework import status
from .models import Publication
from .serializers import PublicationSerializer

# =========================  API V1  ========================= 

class PublicationCreateListView(APIView):
    def post(self, request):
        serializer = PublicationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status.HTTP_201_CREATED)
        return Response(status.HTTP_400_BAD_REQUEST)
    
    def get(self, request):
        publications = Publication.objects.all().order_by('-id')
        serializer = PublicationSerializer(publications, many=True)
        return Response(serializer.data)


class PublicationDetailView(APIView):
    def get(self, request, pk):
        publications = get_object_or_404(Publication, pk=pk)
        serializer = PublicationSerializer(publications)
        return Response(serializer.data)
    
    def patch(self, request, pk):
        publication = get_object_or_404(Publication, pk=pk)
        serializer = PublicationSerializer(publication, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        publication = get_object_or_404(Publication, pk=pk)
        publication.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
        



# =========================  API V2  ========================= 
