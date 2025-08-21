from rest_framework import serializers
from .models import User, Comment, File

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"

class FileSerializer(serializers.ModelSerializer):
    class Meta:
        model = File
        fields = ["file"]

class CommentSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    files = FileSerializer(many=True, read_only=True)
    children = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ["id", "user", "text", "created_at", "files", "children", "parent"]

    def get_children(self, obj):
        return CommentSerializer(obj.children.all(), many=True).data
