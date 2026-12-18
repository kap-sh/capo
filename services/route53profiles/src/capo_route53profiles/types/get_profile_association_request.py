"""Generated from Smithy shape ``com.amazonaws.route53profiles#GetProfileAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.resource_id


class GetProfileAssociationRequest(TypedDict, closed=True):
    profile_association_id: "capo_route53profiles.types.resource_id.ResourceId"
    """<p> The identifier of the association you want to get information about. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetProfileAssociationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetProfileAssociationRequest:
    out: GetProfileAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("ProfileAssociationId") is not None:
        out["profile_association_id"] = data["ProfileAssociationId"]
    else:
        out["profile_association_id"] = ""
    return out
