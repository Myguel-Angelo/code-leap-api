from rest_framework import serializers
from .models import Publication

class PublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publication
        fields = ('id', 'username', 'title', 'content', 'created_datetime')
        read_only_fields = ['id', 'created_datetime']

    def update(self, instance, validated_data):
        #just to confirm 
        validated_data.pop('username', None)
        validated_data.pop('created_datetime', None)
        return super().update(instance, validated_data)