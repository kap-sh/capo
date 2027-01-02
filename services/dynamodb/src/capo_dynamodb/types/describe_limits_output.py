"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeLimitsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.positive_long_object


class DescribeLimitsOutput(TypedDict, closed=True):
    account_max_read_capacity_units: NotRequired[
        "capo_dynamodb.types.positive_long_object.PositiveLongObject"
    ]
    """<p>The maximum total read capacity units that your account allows you to provision across all of your tables in this Region.</p>"""
    account_max_write_capacity_units: NotRequired[
        "capo_dynamodb.types.positive_long_object.PositiveLongObject"
    ]
    """<p>The maximum total write capacity units that your account allows you to provision across all of your tables in this Region.</p>"""
    table_max_read_capacity_units: NotRequired[
        "capo_dynamodb.types.positive_long_object.PositiveLongObject"
    ]
    """<p>The maximum read capacity units that your account allows you to provision for a new table that you are creating in this Region, including the read capacity units provisioned for its global secondary indexes (GSIs).</p>"""
    table_max_write_capacity_units: NotRequired[
        "capo_dynamodb.types.positive_long_object.PositiveLongObject"
    ]
    """<p>The maximum write capacity units that your account allows you to provision for a new table that you are creating in this Region, including the write capacity units provisioned for its global secondary indexes (GSIs).</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeLimitsOutput:
    out: DescribeLimitsOutput = {}  # type: ignore[typeddict-item]
    if data.get("AccountMaxReadCapacityUnits") is not None:
        out["account_max_read_capacity_units"] = data["AccountMaxReadCapacityUnits"]
    if data.get("AccountMaxWriteCapacityUnits") is not None:
        out["account_max_write_capacity_units"] = data["AccountMaxWriteCapacityUnits"]
    if data.get("TableMaxReadCapacityUnits") is not None:
        out["table_max_read_capacity_units"] = data["TableMaxReadCapacityUnits"]
    if data.get("TableMaxWriteCapacityUnits") is not None:
        out["table_max_write_capacity_units"] = data["TableMaxWriteCapacityUnits"]
    return out
