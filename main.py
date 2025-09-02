from enum import Enum
from typing import Annotated, Optional
from fastapi import FastAPI, Query
from pydantic import BaseModel


class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


app = FastAPI()


fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]
fake_user_items_db = {
    1: [{"id": 1, "item_name": "1Foo"}, {"id": 2, "item_name": "1Bar"}, {"id": 3, "item_name": "1Baz"}],
    2: [{"id": 1, "item_name": "2Foo"}, {"id": 2, "item_name": "2Bar"}, {"id": 3, "item_name": "2Baz"}],
    123: [{"id": 1, "item_name": "123Foo"}, {"id": 2, "item_name": "123Bar"}, {"id": 3, "item_name": "123Baz"}],
}

# Basic get in root path with hardcoded response.
@app.get("/")
async def root():
    return {"message": "Hello World"}


# Overload with path parameter "item_id" and query parameter "q".
# Placed first to match with incoming requests over the next one.
# If a query parameter is not set a default value on the function signature, then it is required.
@app.get("/items/{item_id}")
async def read_item(item_id: str, q: Optional[str] = None):
    if q:
        return {"item_id": item_id, "q": q}
    return {"item_id": item_id}


# Get with path parameter "item_id".
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}


# Get with query parameters "skip" and "limit".
@app.get("/items/")
async def read_item(skip: int = 0, limit: int = 10):
    return fake_items_db[skip: skip + limit]


# With string validations.
@app.get("/read_items/")
async def read_items(q: Annotated[str | None, Query(min_length=3, max_length=50, pattern="^fixedquery$")] = None):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

# Parameter based on enum.
@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}

    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}

    return {"model_name": model_name, "message": "Have some residuals"}


# Combining multiple path parameters and query parameters.
@app.get("/users/{user_id}/items/{item_id}")
async def read_user_item(
    user_id: int, item_id: int, q: Optional[str] = None, short: bool = False
):
    items = fake_user_items_db.get(user_id, [])
    item = {}
    for i in items:
        if i.get("id") == item_id:
            item = i
            break
    if q:
        item.update({"q": q})
    if not short:
        item.update(
            {"description": "This is an amazing item that has a long description"}
        )
    return item


@app.post("/items/")
async def create_item(item: Item):
    item_dict = item.dict()
    if item.tax is not None:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict


# An endpoint with both path parameter and body.
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item, q: str | None = None):
    result = {"item_id": item_id, **item.dict()}
    if q:
        result.update({"q": q})
    return result
