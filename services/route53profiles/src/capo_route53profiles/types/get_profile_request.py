"""Generated from Smithy shape ``com.amazonaws.route53profiles#GetProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.resource_id


class GetProfileRequest(TypedDict, closed=True):
    profile_id: "capo_route53profiles.types.resource_id.ResourceId"
    """<p> ID of the Profile. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetProfileRequest) -> dict:
    out: dict = {}
    return out
