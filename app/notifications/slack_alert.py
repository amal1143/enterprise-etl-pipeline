import requests
from app.config.settings import SLACK_WEBHOOK_URL


class SlackAlert:

    def send(self, message):

        requests.post(
            SLACK_WEBHOOK_URL,
            json={
                "text": message
            }
        )

        print("✅ Slack Notification Sent")