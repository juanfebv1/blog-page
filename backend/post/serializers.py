from rest_framework import serializers
from .models import Post, Like, Comment
from rest_framework.validators import ValidationError

class PostSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='author.username', read_only=True)
    email = serializers.CharField(source='author.email', read_only=True)
    team = serializers.IntegerField(source='author.team.id', read_only=True)
    team_name = serializers.CharField(source='author.team.name', read_only=True)
    count_likes = serializers.SerializerMethodField('countLikes')
    count_comments = serializers.SerializerMethodField('countComments')


    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'username', 'email', 'team', 'team_name','posted_on', 'authenticated_permission','team_permission','public_permission', 'count_likes', 'count_comments']

    def countLikes(self, obj):
        return Like.objects.filter(post=obj).count()

    def countComments(self, obj):
        post_id = obj.id
        return Comment.objects.filter(post=obj).count()
    
    def validate(self, attrs):
        authenticated_permission = attrs.get('authenticated_permission', 0)
        team_permission = attrs.get('team_permission', 0)
        public_permission = 1 if attrs.get('public_permission') else 0

        if public_permission > authenticated_permission:
            authenticated_permission = public_permission
        
        if authenticated_permission > team_permission:
            team_permission = authenticated_permission

        attrs['authenticated_permission'] = authenticated_permission
        attrs['team_permission'] = team_permission
        return super().validate(attrs)
    
class LikeSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Like
        fields = ['id', 'post', 'user', 'username', 'email', 'liked_at']

    def validate(self, attrs):
        user = self.context['request'].user
        post = attrs['post']
        
        # Avoid duplicated like from same user
        if Like.objects.filter(post=post, user=user).exists():
            raise ValidationError("You already liked the post.")

        return attrs

class CommentSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'post', 'user', 'username', 'email', 'content', 'commented_at'] 

