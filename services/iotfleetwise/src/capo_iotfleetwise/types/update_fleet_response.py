"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#UpdateFleetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.arn
    import capo_iotfleetwise.types.fleet_id


class UpdateFleetResponse(TypedDict, closed=True):
    id: NotRequired["capo_iotfleetwise.types.fleet_id.fleetId"]
    """<p>The ID of the updated fleet.</p>"""
    arn: NotRequired["capo_iotfleetwise.types.arn.arn"]
    """<p>The Amazon Resource Name (ARN) of the updated fleet.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateFleetResponse:
    out: UpdateFleetResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
