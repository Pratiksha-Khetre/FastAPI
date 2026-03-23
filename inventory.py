from fastapi import FastAPI, Path, HTTPException
from fastapi import HTTPException
from typing import Optional
from pydent import BaseModel


class Item(BaseModel):
    Name : Optional[str] = None
    Price : Optional[int] = None
    Brand : Optional[str] = None

app = FastAPI()

inventory = {
    1 : {
        "Name" : "Milk",
        "Brand" : "General",
        "Price" : 30
    },

    2:{
        "Name" : "shoes",
        "Brand" : "Nike",
        "Price" : 1000
    }
}

# @app.get("/getProd/details")
# def details():
#     for i in inventory:
#         return inventory.items()
    
# @app.get("/getProd/{prod_id}/{field}")
# def getProd(prod_id : int,field : str):
#     return inventory[prod_id][field]

# @app.get("/getProd/{prod_id}/{field}")
# def getProd(prod_id : int, field : str):
#     product = inventory.get(prod_id)
#     if not product:
#         raise HTTPException("Product Not found") 
    
#     if field not in product:
#         raise HTTPException("Field not found")
    
#     return product[field]

# -----------------------------------------------------------------------------------------------------

# Path Parameter - passing the parameter directly after the url

# @app.get("/getProd/{prod_id}")
# def getProd(prod_id : int = Path(description = "Enter the number of ID you want to see", gt=1,)):
#     return inventory[prod_id]

# -----------------------------------------------------------------------------------------------------

# Query parameter - value you want to pass to API through URL after ?

# @app.get("/get-item-id")
# def getitem(name : str, price : int):
#     for id in inventory:
#         if (inventory[id]["Name"] == name and inventory[id]["Price"] == price):
#             return inventory[id]
        
#     return {"Data " : "Not found"}

# -----------------------------------------------------------------------------------------------------
#  Combining Path (item-id) parameter and Query (name) parameter together

# @app.get("/get-item-id/{item_id}")
# def getItem(* ,item_id : int, name : Optional[str] = None, price : int):
#     for id in inventory:
#         if (inventory[id]["Name"] == name and inventory[id]["Price"] == price):
#             return inventory[item_id]
        
#     return {"Data" : "Not Found"}

# -----------------------------------------------------------------------------------------------------

# @app.post("/create-item/{item_id}")
# def createItem(item_id : int , item : Item):
#     if item_id in inventory:
#         raise HTTPException(status_code=400 , detail="Item already exist")

#     inventory[item_id] = item_id
#     return inventory[item_id]
    
    
    # inventory[item_id] = {"name " : item.Name , "Price" : item.Price , "Brand" : item.Brand}
    # return {"message " : "Item created Successfully"}


# Updating value 

@app.put("/update-item/{item_id}")
def updateItem(item_id : int, item : Item):
    if item_id not in inventory:
        return {"Error : Item is not exist"}
    
    else:
        if item.Name != None:
            inventory[item_id]["Name"] = item.Name

        if item.Price != None:
            inventory[item_id]["Price"] = item.Price

        if item.Brand != None:
            inventory[item_id]["Brand"] = item.Brand

        return {"Ok : Item updated Successfully "}
    

@app.get("/Show-item/{item_id}")
def show(item_id : int):
    if item_id in inventory:
        return inventory[item_id]
    
    else: 
        raise HTTPException(status_code=400, detail="Item not found")
    
@app.delete("/delete-item/{item_id}")
def delete(item_id: int):
    if item_id not in inventory:
        raise HTTPException(status_code=400, detail="Item id not found")
    del inventory[item_id]
    return ("Success : Item with {item_id} deleted successfully")





{
  "id": 1,
  "name": "ABC",
  "age": 20,
  "allergies": [
    "Pollen"
  ],
  "phone_no": 9284048808
}