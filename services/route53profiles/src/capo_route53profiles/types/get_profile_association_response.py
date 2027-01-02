"""Generated from Smithy shape ``com.amazonaws.route53profiles#GetProfileAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.profile_association


class GetProfileAssociationResponse(TypedDict, closed=True):
    profile_association: NotRequired[
        "capo_route53profiles.types.profile_association.ProfileAssociation"
    ]
    """<p> Information about the Profile association that you specified in a <code>GetProfileAssociation</code> request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetProfileAssociationResponse:
    out: GetProfileAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProfileAssociation") is not None:
        import capo_route53profiles.types.profile_association

        out["profile_association"] = (
            capo_route53profiles.types.profile_association._deserialize_json(
                data["ProfileAssociation"]
            )
        )
    return out
