# DynamoDB attribute values

Capo's DynamoDB clients take and return tagged values such as `{"N": "36"}`.
Import the four helpers from `capo_dynamodb`. They run locally and work the
same way with `DynamoDBClient` and `AsyncDynamoDBClient`. Never await them.

## Choose the right helper

Use `marshal_item` and `unmarshal_item` for a whole item, key, or map of
expression values. Use `marshal` and `unmarshal` for one attribute, even
when that attribute contains a dictionary.

```python
from capo_dynamodb import marshal, marshal_item, unmarshal, unmarshal_item

item = marshal_item({"age": 36})  # {"age": {"N": "36"}}
marshal({"age": 36})              # {"M": {"age": {"N": "36"}}}
unmarshal_item(item)              # {"age": 36}
unmarshal(item["age"])            # 36
```

Both pairs handle nested values recursively. Convert only once. Passing
an already tagged value through `marshal` wraps it in an extra `M`.

## Write and read an item

Here `users` has a string partition key `id`. Include the sort key too if
the table has one. `put_item` replaces any existing item with the same key.

```python
from capo_dynamodb import AsyncDynamoDBClient, marshal_item, unmarshal_item


async def write_and_read_user():
    async with AsyncDynamoDBClient(region="us-east-1") as db:
        await db.put_item(table_name="users", item=marshal_item({"id": "u1", "name": "Ada", "age": 36}))
        key = marshal_item({"id": "u1"})
        response = await db.get_item(table_name="users", key=key, consistent_read=True)
        return unmarshal_item(response["item"]) if "item" in response else None
```

Use `consistent_read=True` here to see the preceding write. If no item matches,
`get_item` omits `item`. Within an item, `None` writes a `NULL` attribute.
To leave an attribute out, omit its key.

## Expressions and query results

Keep the `:` in value placeholders and marshal their values. Keep `#` name
aliases as plain strings. Here `user_id` is the partition key of `orders`.

```python
from capo_dynamodb import AsyncDynamoDBClient, marshal_item, unmarshal_item


async def orders_for_user(db: AsyncDynamoDBClient, user_id: str):
    async for item in db.iter_query(
        table_name="orders",
        key_condition_expression="#uid = :uid",
        expression_attribute_names={"#uid": "user_id"},
        expression_attribute_values=marshal_item({":uid": user_id}),
    ):
        yield unmarshal_item(item)
```

`iter_query` and `iter_scan` yield individual items across pages. For one
`query` or `scan` page, use `[unmarshal_item(i) for i in page.get("items", [])]`.
When paging manually, pass `last_evaluated_key` straight to `exclusive_start_key`.
It is already tagged.

## Python types and errors

| Python input | DynamoDB tag | Python result |
| --- | --- | --- |
| `str` | `S` | `str` |
| `int`, finite `Decimal` | `N` | `int` or `Decimal` |
| `bytes`, `bytearray` | `B` | `bytes` |
| `bool` | `BOOL` | `bool` |
| `None` | `NULL` | `None` |
| `list`, `tuple`, other sequences | `L` | `list` |
| Mapping with string keys | `M` | `dict` |
| Nonempty set of strings, numbers, or bytes | `SS`, `NS`, or `BS` | `set` |

- Use `from decimal import Decimal` and `Decimal("19.99")` for fractions.
  A `float` raises `TypeError`. An infinite or NaN `Decimal` raises `ValueError`.
- The number's text determines its Python type, including in number sets.
  `"36"` and `"-2"` give `int`. `"36.0"` and `"1E+3"` give `Decimal`.
- Sets and frozensets must contain only strings, only bytes, or only numbers.
  `int` and `Decimal` can mix. Booleans and mixed kinds raise `TypeError`.
  Empty sets raise `ValueError`. Empty lists and maps are fine.
- `unmarshal` raises `ValueError` when no tag and value match. It can accept
  extra keys, so use it for decoding client output, never for input validation.

For type hints, `capo_dynamodb` exports `DynamoValueLike` for the Python
input to `marshal` and `DynamoValue` for the result of `unmarshal`.
