from django.db import models

# my future perspective
# from django.contrib.auth.models import User

class Publication(models.Model):
    
    username = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_datetime = models.DateTimeField(auto_now_add=True)
    # user = models.ForeignKey(User, related_name='owner')

    # def __str__(self):
    #     return f'{self.title} - {self.username}'


"""
The item data structure is as follows:
{
    "id": “number”,
    "username": "string",
    "created_datetime": "datetime",
    "title": "string",
    "content": "string"
}
"""