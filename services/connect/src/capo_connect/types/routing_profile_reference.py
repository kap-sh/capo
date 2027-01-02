"""Generated from Smithy shape ``com.amazonaws.connect#RoutingProfileReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.routing_profile_id


class RoutingProfileReference(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.routing_profile_id.RoutingProfileId"]
    """<p>The identifier of the routing profile.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the routing profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoutingProfileReference:
    out: RoutingProfileReference = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
