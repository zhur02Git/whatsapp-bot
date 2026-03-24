ORDERS = {
    "ORD001": {"customer": "张小明", "status": "已发货", "items": "黑色连衣裙 x1", "tracking": "SF1234567890", "estimated_delivery": "2025-01-20"},
    "ORD002": {"customer": "李美华", "status": "处理中", "items": "白色T恤 x2, 牛仔裤 x1", "tracking": None, "estimated_delivery": "2025-01-22"},
    "ORD003": {"customer": "王大力", "status": "已送达", "items": "运动鞋 x1", "tracking": "SF9876543210", "estimated_delivery": "已送达"},
}
RETURN_POLICY = "退换货政策：收货7天内可申请，商品需保持原包装。质量问题运费我们承担，其他原因买家承担。"
def get_order(order_id):
    return ORDERS.get(order_id.upper())