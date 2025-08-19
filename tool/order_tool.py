from agents import function_tool


@function_tool
def get_order_status(order_id:str):
    """
    tell about order status:
    """

    fake_order ={
        "123": {"status": "Shipped", "tracking_number": "TRACK123"},
        "456": {"status": "Processing", "tracking_number": None},
    }

    order = fake_order.get(order_id)
    if not order:
        return {"error": f"No order found with ID {order_id}"}
    
    
    return {
        "order_id": order_id,
        "status": order["status"],
        "tracking_number":order["tracking_number"]
        
    }
