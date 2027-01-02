"""Generated from Smithy shape ``com.amazonaws.route53profiles#GetProfileResourceAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.profile_resource_association


class GetProfileResourceAssociationResponse(TypedDict, closed=True):
    profile_resource_association: NotRequired[
        "capo_route53profiles.types.profile_resource_association.ProfileResourceAssociation"
    ]
    """<p> Information about the Profile resource association that you specified in a <code>GetProfileResourceAssociation</code> request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetProfileResourceAssociationResponse:
    out: GetProfileResourceAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProfileResourceAssociation") is not None:
        import capo_route53profiles.types.profile_resource_association

        out["profile_resource_association"] = (
            capo_route53profiles.types.profile_resource_association._deserialize_json(
                data["ProfileResourceAssociation"]
            )
        )
    return out
