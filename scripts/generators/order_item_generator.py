import random
from faker import Faker
import pandas as pd

fake = Faker()


def generate_order_items(orders, products, start_id):
    """Legacy function for backward compatibility."""
    rows = []

    order_item_id = start_id

    for order in orders.itertuples():

        number_of_items = random.randint(1, 5)

        selected_products = random.sample(list(products["product_id"]), number_of_items)

        for product_id in selected_products:

            product = products.loc[products.product_id == product_id].iloc[0]

            quantity = random.randint(1, 4)

            rows.append(
                {
                    "order_item_id": order_item_id,
                    "order_id": order.order_id,
                    "product_id": product_id,
                    "quantity": quantity,
                    "unit_price": product.price,
                    "total_amount": round(quantity * product.price, 2),
                }
            )

            order_item_id += 1

    return pd.DataFrame(rows)


def generate_order_items_for_orders(state_manager, orders_df: pd.DataFrame, 
                                    product_ids: list) -> pd.DataFrame:
    """Generate order items for a batch of orders.
    
    Args:
        state_manager: State manager instance for tracking IDs
        orders_df: DataFrame of orders to generate items for
        product_ids: List of valid product IDs to reference
    
    Returns:
        DataFrame with order item records
    """
    if orders_df.empty or not product_ids:
        return pd.DataFrame()
    
    rows = []
    
    for order in orders_df.itertuples():
        # 1-5 items per order
        num_items = random.randint(1, 5)
        selected_products = random.sample(product_ids, min(num_items, len(product_ids)))
        
        for product_id in selected_products:
            order_item_id = state_manager.get_next_id("order_item")
            unit_price = round(random.uniform(10, 500), 2)
            quantity = random.randint(1, 4)
            
            rows.append({
                "order_item_id": order_item_id,
                "order_id": order.order_id,
                "product_id": product_id,
                "quantity": quantity,
                "unit_price": unit_price,
                "total_amount": round(quantity * unit_price, 2)
            })
    
    return pd.DataFrame(rows)
