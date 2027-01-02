"""Generated from Smithy shape ``com.amazonaws.costexplorer#DynamoDBCapacityDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class DynamoDBCapacityDetails(TypedDict, closed=True):
    capacity_units: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The capacity unit of the recommended reservation.</p>"""
    region: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The Amazon Web Services Region of the recommended reservation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DynamoDBCapacityDetails:
    out: DynamoDBCapacityDetails = {}  # type: ignore[typeddict-item]
    if data.get("CapacityUnits") is not None:
        out["capacity_units"] = data["CapacityUnits"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    return out
