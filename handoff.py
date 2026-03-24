# handoff.py — 转发消息给人工客服
import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))

def notify_agent(customer_number: str, customer_message: str):
    """转发客户消息到客服 WhatsApp"""
    agent_number = os.getenv("AGENT_WHATSAPP")
    sandbox_number = os.getenv("TWILIO_SANDBOX_NUMBER")

    message = client.messages.create(
        from_=sandbox_number,
        to=agent_number,
        body=f"🔔 *人工客服请求*\n客户: {customer_number}\n消息: {customer_message}\n\n请直接联系客户处理。"
    )
    print(f"✅ 已通知客服: {message.sid}")