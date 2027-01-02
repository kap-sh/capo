"""Generated from Smithy shape ``com.amazonaws.route53profiles#UpdateProfileResourceAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.profile_resource_association


class UpdateProfileResourceAssociationResponse(TypedDict, closed=True):
    profile_resource_association: NotRequired[
        "capo_route53profiles.types.profile_resource_association.ProfileResourceAssociation"
    ]
    """<p> Information about the <code>UpdateProfileResourceAssociation</code> request, including a status message. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateProfileResourceAssociationResponse:
    out: UpdateProfileResourceAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProfileResourceAssociation") is not None:
        import capo_route53profiles.types.profile_resource_association

        out["profile_resource_association"] = (
            capo_route53profiles.types.profile_resource_association._deserialize_json(
                data["ProfileResourceAssociation"]
            )
        )
    return out
