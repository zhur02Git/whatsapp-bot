from bot import process_message

print("=== 测试多轮对话 ===")
convos = [
    ("我的订单 ORD001 到哪里了？", "+65111"),
    ("快递单号是多少？", "+65111"),        # 不重复输入订单号
    ("预计几号到？", "+65111"),            # 继续追问
]
for msg, phone in convos:
    print(f"\n👤 用户: {msg}")
    print(f"🤖 小易: {process_message(msg, phone)}")
    print("-" * 40)

print("\n=== 测试多语言 ===")
lang_tests = [
    ("What is your return policy?", "+65222"),
    ("Where is my order ORD002?", "+65222"),
    ("Boleh saya tukar barang?", "+65333"),   # 马来文
]
for msg, phone in lang_tests:
    print(f"\n👤 用户: {msg}")
    print(f"🤖 小易: {process_message(msg, phone)}")
    print("-" * 40)