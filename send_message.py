import json
import os
import urllib.request

def lambda_handler(event, context):
    slack_webhook_url = os.environ['SLACK_WEBHOOK_URL']
    message = {"text": "🚀 Lambda function has been triggered!"}
    
    req = urllib.request.Request(
        slack_webhook_url,
        data=json.dumps(message).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    urllib.request.urlopen(req)
    
    return {"statusCode": 200, "body": json.dumps("Message sent to Slack!")}
