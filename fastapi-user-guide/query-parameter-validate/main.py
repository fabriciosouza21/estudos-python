from fastapi import FastAPI, Query
from enum import Enum
from pydantic import BaseModel, Required
from typing import Union, Annotated


app = FastAPI()


#optinal query parameters
@app.get("/items1/")
async def read_items(
    q: Annotated[
        str | None, Query(title="query validations REgex",min_length=3, max_length=50, regex="^fixedquery$")
    ] = None
):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

#requerid query parameters the best way
@app.get("/items2/")
async def read_items(q: Annotated[str, Query(title="query obrigatorio - best way", min_length=3)]):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

#Ellipsis
@app.get("/items3/")
async def read_items(q: Annotated[str, Query(title="query obrigatorio - ellipsis",min_length=3)] = ...):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

#requerid none
@app.get("/items4/")
async def read_items(q: Annotated[str | None, Query(title="query obrigatorio - ou None ellipsis",min_length=3)] = ...):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

#Requerid pydantic
@app.get("/items5/")
async def read_items(q: Annotated[str, Query(title="query obrigatorio - pendatic",min_length=3)] = Required):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

#Query parameter list / multiple values

@app.get("/items6/")
async def read_items(q: Annotated[list[str], Query( title="Lista com valor padrão")] = ["foo", "bar"]):
    query_items = {"q": q}
    return query_items

#Using list
@app.get("/items7/")
async def read_items(q: Annotated[list, Query(title="Lista com valor padrão vazio")] = []):
    query_items = {"q": q}
    return query_items

@app.get("/items8/")
async def read_items(
    q: Annotated[str | None, Query(title="Query string", min_length=3)] = None
):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

#meta dados api

@app.get("/items9/")
async def read_items(
    q: Annotated[
        str | None,
        Query(
            title="Query string",
            description="Query string for the items to search in the database that have a good match",
            min_length=3,
        ),
    ] = None
):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results


#Alias

@app.get("/items10/")
async def read_items(q: Annotated[str | None, Query(alias="item-query", title="Alias")] = None):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

#deprecated
@app.get("/items11/")
async def read_items(
    q: Annotated[
        str | None,
        Query(
            alias="item-query - drepicated",
            title="Query string",
            description="Query string for the items to search in the database that have a good match",
            min_length=3,
            max_length=50,
            regex="^fixedquery$",
            deprecated=True,
        ),
    ] = None
):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

#hide in docs
@app.get("/items/")
async def read_items(
    hidden_query: Annotated[str | None, Query(include_in_schema=False)] = None
):
    if hidden_query:
        return {"hidden_query": hidden_query}
    else:
        return {"hidden_query": "Not found"}

#Recap
#You can declare additional validations and metadata for your parameters.

#Generic validations and metadata:

#alias
#title
#description
#deprecated
#Validations specific for strings:

#min_length
#max_length
#regex
#In these examples you saw how to declare validations for str values.

#See the next chapters to see how to declare validations for other types, like numbers.
