import anthropic, re
from orders import get_order, RETURN_POLICY

client = anthropic.Anthropic()
conversation_history = {}

SYSTEM_PROMPT = f"""你是ShopEasy客服小易。职责：订单查询、退换货说明、转接人工。

退换货政策：{RETURN_POLICY}

规则：
- 自动检测用户语言，用同样的语言回复（中文用中文，英文用英文，马来文用马来文）
- 回复简短友好
- 记住对话上下文，用户不需要重复输入订单号
- 不要编造订单信息
- 无法解决时引导输入"人工客服"
"""

def extract_order_id(message: str):
    match = re.search(r"ORD\d+", message.upper())
    return match.group() if match else None

def process_message(user_message: str, phone_number: str) -> str:
    if any(kw in user_message.lower() for kw in ["人工", "客服", "真人", "转接", "human", "agent"]):
        from handoff import notify_agent
        notify_agent(phone_number, user_message)
        return "🙋 已通知人工客服，稍后会主动联系您！\nWorking hours: Mon-Sat 9:00-18:00"

    if phone_number not in conversation_history:
        conversation_history[phone_number] = []

    history = conversation_history[phone_number]

    order_id = extract_order_id(user_message)
    if not order_id:
        for h in reversed(history):
            if h["role"] == "user":
                order_id = extract_order_id(h["content"])
                if order_id:
                    break

    order_context = ""
    if order_id:
        order = get_order(order_id)
        order_context = f"\n\n[订单数据] {order_id}: {order}" if order else f"\n\n[订单数据] 未找到订单号 {order_id}"

    history.append({"role": "user", "content": user_message + order_context})

    if len(history) > 10:
        history = history[-10:]
        conversation_history[phone_number] = history

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=300,
        system=SYSTEM_PROMPT,
        messages=history
    )

    reply = response.content[0].text
    history.append({"role": "assistant", "content": reply})

    return reply