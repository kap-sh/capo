"""Generated from Smithy shape ``com.amazonaws.dynamodb#Capacity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.consumed_capacity_units


class Capacity(TypedDict, closed=True):
    read_capacity_units: NotRequired[
        "capo_dynamodb.types.consumed_capacity_units.ConsumedCapacityUnits"
    ]
    """<p>The total number of read capacity units consumed on a table or an index.</p>"""
    write_capacity_units: NotRequired[
        "capo_dynamodb.types.consumed_capacity_units.ConsumedCapacityUnits"
    ]
    """<p>The total number of write capacity units consumed on a table or an index.</p>"""
    capacity_units: NotRequired[
        "capo_dynamodb.types.consumed_capacity_units.ConsumedCapacityUnits"
    ]
    """<p>The total number of capacity units consumed on a table or an index.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Capacity:
    out: Capacity = {}  # type: ignore[typeddict-item]
    if data.get("ReadCapacityUnits") is not None:
        out["read_capacity_units"] = float(data["ReadCapacityUnits"])
    if data.get("WriteCapacityUnits") is not None:
        out["write_capacity_units"] = float(data["WriteCapacityUnits"])
    if data.get("CapacityUnits") is not None:
        out["capacity_units"] = float(data["CapacityUnits"])
    return out
