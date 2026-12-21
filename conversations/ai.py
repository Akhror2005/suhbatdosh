from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

def generate_reply(*, system_prompt, summary, history, user_text):
    if settings.AI_PROVIDER == "gemini":
        return _generate_gemini_reply(system_prompt=system_prompt, summary=summary, history=history, user_text=user_text)
    if settings.AI_PROVIDER != "openai":
        raise ImproperlyConfigured("AI_PROVIDER openai yoki gemini bo‘lishi kerak.")
    from openai import OpenAI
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

def _generate_gemini_reply(*, system_prompt, summary, history, user_text):
    if not settings.GEMINI_API_KEY:
        raise ImproperlyConfigured("GEMINI_API_KEY sozlanmagan.")
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    instruction = system_prompt or "Sen o‘zbek tilida tabiiy suhbat qiladigan AI hamrohsan."
    if summary:
        instruction += "\n\nSuhbat xulosasi: " + summary
    contents = [
        {"role": "user" if item.role == "user" else "model", "parts": [{"text": item.content}]}
        for item in history if item.role in ("user", "assistant")
    ]
    contents.append({"role": "user", "parts": [{"text": user_text}]})
    response = client.models.generate_content(
        model=settings.GEMINI_MODEL,
        contents=contents,
        config=types.GenerateContentConfig(system_instruction=instruction),
    )
    usage = response.usage_metadata
    return (
        response.text or "",
        response.model_version or settings.GEMINI_MODEL,
        usage.prompt_token_count if usage else 0,
        usage.candidates_token_count if usage else 0,
    )
