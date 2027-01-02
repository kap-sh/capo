"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservedCapacityDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.dynamo_db_capacity_details


class ReservedCapacityDetails(TypedDict, closed=True):
    dynamo_db_capacity_details: NotRequired[
        "capo_cost_explorer.types.dynamo_db_capacity_details.DynamoDBCapacityDetails"
    ]
    """<p>The DynamoDB reservations that Amazon Web Services recommends that you purchase.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReservedCapacityDetails:
    out: ReservedCapacityDetails = {}  # type: ignore[typeddict-item]
    if data.get("DynamoDBCapacityDetails") is not None:
        import capo_cost_explorer.types.dynamo_db_capacity_details

        out["dynamo_db_capacity_details"] = (
            capo_cost_explorer.types.dynamo_db_capacity_details._deserialize_aws_json_1_1(
                data["DynamoDBCapacityDetails"]
            )
        )
    return out
