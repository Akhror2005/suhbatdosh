import logging

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured, ValidationError
from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import serializers, status
from rest_framework.exceptions import APIException
from rest_framework.response import Response
from rest_framework.views import APIView

from characters.models import Character
from wallets.models import WalletTransaction
from wallets.services import change_balance
from .ai import generate_reply
from .models import Conversation, Message

logger = logging.getLogger(__name__)

class ChatInputSerializer(serializers.Serializer):
    character_id = serializers.IntegerField()
    message = serializers.CharField(max_length=8000, trim_whitespace=True)
    conversation_id = serializers.IntegerField(required=False)

class ChatView(APIView):
    def post(self, request):
        data = ChatInputSerializer(data=request.data); data.is_valid(raise_exception=True)
        values = data.validated_data
        character = get_object_or_404(Character, pk=values["character_id"], is_active=True)
        conversation_id = values.get("conversation_id")
        if conversation_id:
            conversation = get_object_or_404(Conversation, pk=conversation_id, user=request.user, character=character)
        else:
            conversation = Conversation.objects.create(user=request.user, character=character, title=values["message"][:160])
        user_message = values["message"]
        cost = settings.AI_ENERGY_COST
        if cost < 0: raise APIException("AI_ENERGY_COST manfiy bo‘lishi mumkin emas.")
        try:
            with transaction.atomic():
                if cost:
                    change_balance(user=request.user, currency=WalletTransaction.Currency.ENERGY, amount=-cost,
                                   reason="ai_chat", description=f"{character.name} bilan suhbat")
                current_message = Message.objects.create(conversation=conversation, role=Message.Role.USER, content=user_message)
                history = list(conversation.messages.exclude(pk=current_message.pk).order_by("-created_at")[:20])
                history.reverse()
                reply, model, input_tokens, output_tokens = generate_reply(
                    system_prompt=character.system_prompt, summary=conversation.summary, history=history, user_text=user_message)
                Message.objects.create(conversation=conversation, role=Message.Role.ASSISTANT, content=reply,
                    model_name=model, input_tokens=input_tokens, output_tokens=output_tokens)
                conversation.save(update_fields=["updated_at"])
        except ValidationError as exc:
            raise APIException(str(exc))
        except Exception as exc:
            if isinstance(exc, APIException): raise
            logger.exception("AI chat request failed", extra={
                "user_id": request.user.pk,
                "conversation_id": conversation.pk,
                "character_id": character.pk,
            })
            raise APIException("AI xizmatiga hozir ulanib bo‘lmadi.")
        return Response({"conversation_id": conversation.id, "reply": reply,
                         "usage": {"input_tokens": input_tokens, "output_tokens": output_tokens},
                         "energy_cost": cost}, status=status.HTTP_200_OK)
