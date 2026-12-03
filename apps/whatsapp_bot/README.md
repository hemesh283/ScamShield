# Scam Shield — WhatsApp Bot

Owner: Member 4 (App, Bot & Integration)

The WhatsApp bot allows users to forward suspicious messages directly to the
Scam Shield WhatsApp number and receive an instant verdict in reply.

## How It Works

1. User forwards a suspicious message (or shares an image/audio) to the bot's
   WhatsApp number.
2. The bot receives the message via the WhatsApp Cloud API webhook.
3. The bot calls `services/api` POST /check and receives a verdict.
4. The bot replies to the user with the verdict, risk score, explanation and
   report links — in the same language the user wrote in.

## Setup

```bash
cd apps/whatsapp_bot
pip install -r requirements.txt
cp ../../.env.example ../../.env   # fill in WHATSAPP_TOKEN and WHATSAPP_PHONE_NUMBER_ID
python bot.py
```

The bot must be reachable from the internet for the WhatsApp Cloud API webhook
to work. Use `ngrok` or a cloud deployment for development.

## Configuration

| Variable                   | Purpose                                    |
|----------------------------|--------------------------------------------|
| `WHATSAPP_TOKEN`           | Bearer token for WhatsApp Cloud API        |
| `WHATSAPP_PHONE_NUMBER_ID` | Phone number ID from Meta Developer portal |
| `API_SERVICE_URL`          | URL of the `services/api` gateway          |

## References

- [WhatsApp Cloud API Docs](https://developers.facebook.com/docs/whatsapp/cloud-api/)
- [Webhook Setup Guide](https://developers.facebook.com/docs/whatsapp/cloud-api/guides/set-up-webhooks)
