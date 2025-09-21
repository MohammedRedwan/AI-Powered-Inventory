from fastapi import APIRouter
from database.models import User, Product, Sale, Return
from database.config import client, usersCollection, productsCollection, salesCollection, returnsCollection
from bson import ObjectId
from database.schemas import products_to_dict, products_to_list, users_to_dict, users_to_list, sales_to_dict, sales_to_list, returns_to_dict, returns_to_list

router = APIRouter()
@router.get("/")
def read_root():
    return {"Hello": "World"}

@router.get("/users")
def read_users():
    all_users = list(usersCollection.find())
    return users_to_list(all_users)

@router.post("/users")
def create_user(user: User):
    result = usersCollection.insert_one(dict(user))
    return {"message": "Successfully created user"}

@router.put("/users/{user_id}")
def update_user(user_id: str, user: User):
    result = usersCollection.update_one({"_id": ObjectId(user_id)}, {"$set": dict(user)})
    if result.modified_count == 1:
        return {"message": "Successfully updated user"}
    return {"message": "User not found"}

@router.delete("/users/{user_id}")
def delete_user(user_id: str):
    result = usersCollection.delete_one({"_id": ObjectId(user_id)})
    if result.deleted_count == 1:
        return {"message": "Successfully deleted user"}
    return {"message": "User not found"}

@router.get("/products")
def read_products():
    all_products = list(productsCollection.find())
    return products_to_list(all_products)

@router.post("/products")
def create_product(product: Product):
    result = productsCollection.insert_one(dict(product))
    return {"message": "Successfully created product"}

@router.put("/products/{product_id}")
def update_product(product_id: str, product: Product):
    result = productsCollection.update_one({"_id": ObjectId(product_id)}, {"$set": dict(product)})
    if result.modified_count == 1:
        return {"message": "Successfully updated product"}
    return {"message": "Product not found"}

@router.delete("/products/{product_id}")
def delete_product(product_id: str):
    result = productsCollection.delete_one({"_id": ObjectId(product_id)})
    if result.deleted_count == 1:
        return {"message": "Successfully deleted product"}
    return {"message": "Product not found"}

@router.get("/sales")
def read_sales():
    all_sales = list(salesCollection.find())
    return sales_to_list(all_sales)

@router.post("/sales")
def create_sale(sale: Sale):
    result = salesCollection.insert_one(dict(sale))
    return {"message": "Successfully created sale"}

@router.put("/sales/{sale_id}")
def update_sale(sale_id: str, sale: Sale):
    result = salesCollection.update_one({"_id": ObjectId(sale_id)}, {"$set": dict(sale)})
    if result.modified_count == 1:
        return {"message": "Successfully updated sale"}
    return {"message": "Sale not found"}

@router.delete("/sales/{sale_id}")
def delete_sale(sale_id: str):
    result = salesCollection.delete_one({"_id": ObjectId(sale_id)})
    if result.deleted_count == 1:
        return {"message": "Successfully deleted sale"}
    return {"message": "Sale not found"}

@router.get("/returns")
def read_returns():
    all_returns = list(returnsCollection.find())
    return returns_to_list(all_returns)

@router.post("/returns")
def create_return(return_item: Return):
    result = returnsCollection.insert_one(dict(return_item))
    return {"message": "Successfully created return"}

@router.put("/returns/{return_id}")
def update_return(return_id: str, return_item: Return):
    result = returnsCollection.update_one({"_id": ObjectId(return_id)}, {"$set": dict(return_item)})
    if result.modified_count == 1:
        return {"message": "Successfully updated return"}
    return {"message": "Return not found"}

@router.delete("/returns/{return_id}")
def delete_return(return_id: str):
    result = returnsCollection.delete_one({"_id": ObjectId(return_id)})
    if result.deleted_count == 1:
        return {"message": "Successfully deleted return"}
    return {"message": "Return not found"}

