"""Generated from Smithy shape ``com.amazonaws.odb#GetOdbPeeringConnectionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_id_or_arn


class GetOdbPeeringConnectionInput(TypedDict, closed=True):
    odb_peering_connection_id: "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    """<p>The unique identifier of the ODB peering connection to retrieve information about.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetOdbPeeringConnectionInput) -> dict:
    out: dict = {}
    out["odbPeeringConnectionId"] = value["odb_peering_connection_id"]
    return out
