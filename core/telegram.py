import logging
from http.client import HTTPException
from urllib.parse import urlencode
from urllib.request import urlopen

from django.conf import settings

logger = logging.getLogger(__name__)


def notify_new_message(msg):
    """Yangi xabarni Telegram'ga yuboradi. Xato bo'lsa, forma ishlashiga xalaqit bermaydi."""
    token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID
    if not token or not chat_id:
        return False

    text = f'Portfolio: yangi xabar\n\nIsm: {msg.name}\nAloqa: {msg.contact}\n\n{msg.message}'
    data = urlencode({'chat_id': chat_id, 'text': text}).encode()
    try:
        with urlopen(f'https://api.telegram.org/bot{token}/sendMessage', data=data, timeout=5):
            return True
    except (OSError, HTTPException, ValueError) as exc:
        # Xato matnida token bo'lishi mumkin, shuning uchun faqat turi va kodi yoziladi.
        logger.error('Telegram xabari yuborilmadi: %s %s', type(exc).__name__, getattr(exc, 'code', ''))
        return False
