from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import permissions
from django.db.models import Q, Max
from django.utils import timezone
from .models import Conversation, Message
from .serializers import (
    ConversationSerializer, ConversationCreateSerializer,
    MessageSerializer, SendMessageSerializer
)


class ConversationViewSet(viewsets.ModelViewSet):
    serializer_class = ConversationSerializer

    def get_queryset(self):
        return Conversation.objects.filter(
            participants=self.request.user, is_active=True
        ).annotate(last_message_time=Max('messages__created_at')).order_by('-last_message_time')

    def create(self, request, *args, **kwargs):
        serializer = ConversationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        from django.contrib.auth import get_user_model
        User = get_user_model()

        try:
            participant = User.objects.get(id=serializer.validated_data['participant_id'])
        except User.DoesNotExist:
            return Response({'error': 'Usuario no encontrado.'}, status=404)

        existing = Conversation.objects.filter(
            participants=request.user
        ).filter(
            participants=participant
        ).first()

        if existing:
            return Response(ConversationSerializer(existing, context={'request': request}).data)

        conversation = Conversation.objects.create()
        conversation.participants.add(request.user, participant)

        initial_message = serializer.validated_data.get('initial_message', '')
        if initial_message:
            Message.objects.create(
                conversation=conversation,
                sender=request.user,
                content=initial_message,
            )

        return Response(
            ConversationSerializer(conversation, context={'request': request}).data,
            status=201
        )

    @action(detail=True, methods=['get'])
    def messages(self, request, pk=None):
        conversation = self.get_object()
        messages = conversation.messages.all().order_by('created_at')

        page = self.paginate_queryset(messages)
        if page is not None:
            serializer = MessageSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = MessageSerializer(messages, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def send_message(self, request, pk=None):
        conversation = self.get_object()
        serializer = SendMessageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        message = Message.objects.create(
            conversation=conversation,
            sender=request.user,
            content=serializer.validated_data['content'],
            message_type=serializer.validated_data.get('message_type', 'text'),
            image=serializer.validated_data.get('image'),
            product_id=serializer.validated_data.get('product_id'),
        )

        conversation.save()

        return Response(MessageSerializer(message).data, status=201)

    @action(detail=True, methods=['post'])
    def mark_read(self, request, pk=None):
        conversation = self.get_object()
        conversation.messages.filter(
            is_read=False
        ).exclude(
            sender=request.user
        ).update(is_read=True, read_at=timezone.now())
        return Response({'status': 'ok'})
