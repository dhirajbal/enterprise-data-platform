from pathlib import Path
import random
import numpy as np
from faker import Faker

from generators.customer_generator import generate_customers
from generators.product_generator import generate_products
from generators.order_generator import generate_orders
from generators.order_item_generator import generate_order_items

from utils.config import load_config
from utils.file_writer import write_parquet

config = load_config()

random.seed(config["seed"])
np.random.seed(config["seed"])
Faker.seed(config["seed"])

RAW = Path("/opt/airflow/data/raw")

CUSTOMERS = RAW / "customers"
PRODUCTS = RAW / "products"
ORDERS = RAW / "orders"
ORDER_ITEMS = RAW / "order_items"


# def generate_customers(n):
#     rows = []

#     for cid in range(1, n + 1):

#         rows.append({

#             "customer_id": cid,

#             "first_name": fake.first_name(),

#             "last_name": fake.last_name(),

#             "email": fake.email(),

#             "city": fake.city(),

#             "state": fake.state(),

#             "country": fake.country(),

#             "created_at": fake.date_between("-3y", "today")
#         })

#     return pd.DataFrame(rows)

# def generate_products(n):
#     categories = [
#         "Electronics",
#         "Clothing",
#         "Home",
#         "Sports",
#         "Books",
#         "Beauty",
#         "Toys",
#     ]

#     rows = []

#     for pid in range(1, n + 1):
#         price = round(random.uniform(10, 3000), 2)

#         rows.append({
#             "product_id": pid,
#             "product_name": fake.word().title(),
#             "category": random.choice(categories),
#             "price": price,
#             "cost": round(price * random.uniform(0.5, 0.8), 2),
#             "created_at": fake.date_between("-2y", "today")
#         })

#     return pd.DataFrame(rows)

# def generate_orders(customers, n):

#     statuses = [
#         "PLACED",
#         "SHIPPED",
#         "DELIVERED",
#         "CANCELLED"
#     ]

#     rows = []

#     for oid in range(1, n + 1):

#         rows.append({
#             "order_id": oid,
#             "customer_id": random.choice(customers["customer_id"]),
#             "order_date": fake.date_between("-1y", "today"),
#             "status": random.choice(statuses)
#         })

#     return pd.DataFrame(rows)

# def generate_order_items(orders, products):

#     rows = []

#     order_item_id = 1

#     for order in orders.itertuples():

#         number_of_items = random.randint(1, 5)

#         selected_products = random.sample(
#             list(products["product_id"]),
#             number_of_items
#         )

#         for product_id in selected_products:

#             product = products.loc[
#                 products.product_id == product_id
#             ].iloc[0]

#             quantity = random.randint(1, 4)

#             rows.append({

#                 "order_item_id": order_item_id,

#                 "order_id": order.order_id,

#                 "product_id": product_id,

#                 "quantity": quantity,

#                 "unit_price": product.price,

#                 "total_amount": round(
#                     quantity * product.price,
#                     2
#                 )

#             })

#             order_item_id += 1

#     return pd.DataFrame(rows)


customers = generate_customers(start_id=1, count=config["customers_per_day"])

products = generate_products(start_id=1, count=config["products_initial"])

orders = generate_orders(customers, start_id=1, count=config["orders_per_day"])

order_items = generate_order_items(orders, products, start_id=1)

write_parquet(customers, CUSTOMERS, "customers.parquet")

write_parquet(products, PRODUCTS, "products.parquet")

write_parquet(orders, ORDERS, "orders.parquet")

write_parquet(order_items, ORDER_ITEMS, "order_items.parquet")

print("Data generation completed.")
