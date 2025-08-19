from rest_framework import serializers
from .models import Article, Categorie, Message
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = ['id', 'nom']

class ArticleSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    categorie = CategorieSerializer()

    class Meta:
        model = Article
        fields = ['id', 'titre', 'description', 'prix', 'image', 'user', 'categorie', 'created_at']

class MessageSerializer(serializers.ModelSerializer):
    sender = UserSerializer(read_only=True)
    receiver = UserSerializer()

    class Meta:
        model = Message
        fields = ['id', 'sender', 'receiver', 'contenu', 'created_at']
