"""Generated from Smithy shape ``com.amazonaws.connect#DescribeRoutingProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.routing_profile


class DescribeRoutingProfileResponse(TypedDict, closed=True):
    routing_profile: NotRequired["capo_connect.types.routing_profile.RoutingProfile"]
    """<p>The routing profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRoutingProfileResponse:
    out: DescribeRoutingProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("RoutingProfile") is not None:
        import capo_connect.types.routing_profile

        out["routing_profile"] = capo_connect.types.routing_profile._deserialize_json(
            data["RoutingProfile"]
        )
    return out
