def users_to_dict(users) -> dict:
    return{
        "id": str(users["_id"]),
        "username": users["username"],
        "role": users["role"]
    }
def users_to_list(all_users) -> list:
    return [users_to_dict(user) for user in all_users]

def products_to_dict(products) -> dict:
    return{
        "id": str(products["_id"]),
        "name": products["name"],
        "description": products["description"],
        "price": products["price"],
        "quantity": products["quantity"],
        "category": products["category"]
    }
def products_to_list(all_products) -> list:
    return [products_to_dict(product) for product in all_products]

def sales_to_dict(sales) -> dict:
    return{
        "id": str(sales["_id"]),
        "product_id": sales["product_id"],
        "user_id": sales["user_id"],
        "quantity": sales["quantity"],
        "total_price": sales["total_price"],
        "date": sales["date"]
    }
def sales_to_list(all_sales) -> list:
    return [sales_to_dict(sale) for sale in all_sales]

def returns_to_dict(returns) -> dict:
    return{
        "id": str(returns["_id"]),
        "sale_id": returns["sale_id"],
        "reason": returns["reason"],
        "date": returns["date"]
    }
    
def returns_to_list(all_returns) -> list:
    return [returns_to_dict(ret) for ret in all_returns]
