"""Generated from Smithy shape ``com.amazonaws.connect#CreateRoutingProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.routing_profile_id


class CreateRoutingProfileResponse(TypedDict, closed=True):
    routing_profile_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the routing profile.</p>"""
    routing_profile_id: NotRequired[
        "capo_connect.types.routing_profile_id.RoutingProfileId"
    ]
    """<p>The identifier of the routing profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRoutingProfileResponse:
    out: CreateRoutingProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("RoutingProfileArn") is not None:
        out["routing_profile_arn"] = data["RoutingProfileArn"]
    if data.get("RoutingProfileId") is not None:
        out["routing_profile_id"] = data["RoutingProfileId"]
    return out
