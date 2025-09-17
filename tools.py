# Standard imports
import uuid
from typing import List, Dict, Any

# Third-party imports
from langchain.tools import tool

# Local imports
from models import Product, session

# Define LangChain tools for interacting with the database
@tool
def list_available_products() -> List[Dict[str, Any]]:
    """
    List all available products in the inventory with their quantities.
    Returns a list of products with their details.
    """
    products = session.query(Product).all()
    return [{"id": p.id, "name": p.name, "amount": p.amount} for p in products]

@tool
def get_product_details(product_name: str) -> Dict[str, Any]:
    """
    Get details about a specific product by name.
    Args:
        product_name: The name of the product to look up
    Returns:
        A dictionary with product details or a message if not found
    """
    product = session.query(Product).filter(Product.name.ilike(f"%{product_name}%")).first()
    if product:
        return {"id": product.id, "name": product.name, "amount": product.amount}
    return {"error": f"Product '{product_name}' not found in inventory"}

@tool
def place_order(product_name: str) -> Dict[str, Any]:
    """
    Place an order for a product and update inventory.
    Args:
        product_name: The name of the product to order
    Returns:
        A dictionary with order details or error message
    """
    product = session.query(Product).filter(Product.name.ilike(f"%{product_name}%")).first()
    
    if not product:
        return {"status": "error", "message": f"Product '{product_name}' not found in inventory"}
    
    if product.amount < 1:
        return {"status": "error", "message": f"Sorry, {product.name} is out of stock"}
    
    # Generate tracking ID and update inventory
    tracking_id = str(uuid.uuid4())
    product.amount -= 1
    session.commit()
    
    return {
        "status": "success", 
        "message": f"Order placed successfully for {product.name}",
        "tracking_id": tracking_id,
        "product": product.name,
        "remaining_stock": product.amount
    }

@tool
def check_stock(product_name: str) -> Dict[str, Any]:
    """
    Check if a product is in stock and how many units are available.
    Args:
        product_name: The name of the product to check
    Returns:
        A dictionary with stock information
    """
    product = session.query(Product).filter(Product.name.ilike(f"%{product_name}%")).first()
    
    if not product:
        return {"status": "error", "message": f"Product '{product_name}' not found in inventory"}
    
    return {
        "status": "success",
        "product": product.name,
        "in_stock": product.amount > 0,
        "amount": product.amount
    }
