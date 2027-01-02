"""Generated from Smithy shape ``com.amazonaws.route53profiles#AssociateResourceToProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.profile_resource_association


class AssociateResourceToProfileResponse(TypedDict, closed=True):
    profile_resource_association: NotRequired[
        "capo_route53profiles.types.profile_resource_association.ProfileResourceAssociation"
    ]
    """<p> Infromation about the <code>AssociateResourceToProfile</code>, including a status message. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateResourceToProfileResponse:
    out: AssociateResourceToProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProfileResourceAssociation") is not None:
        import capo_route53profiles.types.profile_resource_association

        out["profile_resource_association"] = (
            capo_route53profiles.types.profile_resource_association._deserialize_json(
                data["ProfileResourceAssociation"]
            )
        )
    return out
