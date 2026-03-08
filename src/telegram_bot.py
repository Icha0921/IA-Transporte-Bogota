import requests

def send_telegram_alert(message, bot_token, chat_id):
    """
    Envía una notificación push a los supervisores de TransMilenio.
    """
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": f"⚠️ ALERTA DE MOVILIDAD BOGOTÁ ⚠️\n\n{message}",
        "parse_mode": "Markdown"
    }
    try:
        response = requests.post(url, data=payload)
        return response.status_code == 200
    except Exception as e:
        print(f"Error enviando alerta: {e}")
        return False