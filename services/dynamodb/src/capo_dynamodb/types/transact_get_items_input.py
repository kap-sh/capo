"""Generated from Smithy shape ``com.amazonaws.dynamodb#TransactGetItemsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.return_consumed_capacity
    import capo_dynamodb.types.transact_get_item_list


class TransactGetItemsInput(TypedDict, closed=True):
    transact_items: "capo_dynamodb.types.transact_get_item_list.TransactGetItemList"
    """<p>An ordered array of up to 100 <code>TransactGetItem</code> objects, each of which contains a <code>Get</code> structure.</p>"""
    return_consumed_capacity: NotRequired[
        "capo_dynamodb.types.return_consumed_capacity.ReturnConsumedCapacity"
    ]
    """<p>A value of <code>TOTAL</code> causes consumed capacity information to be returned, and a value of <code>NONE</code> prevents that information from being returned. No other value is valid.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TransactGetItemsInput) -> dict:
    out: dict = {}
    import capo_dynamodb.types.transact_get_item_list

    out["TransactItems"] = (
        capo_dynamodb.types.transact_get_item_list._serialize_aws_json_1_0(
            value["transact_items"]
        )
    )
    if "return_consumed_capacity" in value:
        import capo_dynamodb.types.return_consumed_capacity

        out["ReturnConsumedCapacity"] = (
            capo_dynamodb.types.return_consumed_capacity._serialize_aws_json_1_0(
                value["return_consumed_capacity"]
            )
        )
    return out
