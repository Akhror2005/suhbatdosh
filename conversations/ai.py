from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from openai import OpenAI

def generate_reply(*, system_prompt, summary, history, user_text):
    if not settings.OPENAI_API_KEY:
        raise ImproperlyConfigured("OPENAI_API_KEY sozlanmagan.")
    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    messages = [{"role": "system", "content": system_prompt}]
    if summary: messages.append({"role": "system", "content": "Suhbat xulosasi: " + summary})
    messages.extend({"role": item.role, "content": item.content} for item in history if item.role in ("user", "assistant"))
    messages.append({"role": "user", "content": user_text})
    response = client.chat.completions.create(model=settings.OPENAI_MODEL, messages=messages)
    choice = response.choices[0]
    usage = response.usage
    return choice.message.content or "", response.model, (usage.prompt_tokens if usage else 0), (usage.completion_tokens if usage else 0)
