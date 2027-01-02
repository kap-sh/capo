"""Generated from Smithy shape ``com.amazonaws.route53profiles#DisassociateProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.profile_association


class DisassociateProfileResponse(TypedDict, closed=True):
    profile_association: NotRequired[
        "capo_route53profiles.types.profile_association.ProfileAssociation"
    ]
    """<p> Information about the <code>DisassociateProfile</code> request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateProfileResponse:
    out: DisassociateProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProfileAssociation") is not None:
        import capo_route53profiles.types.profile_association

        out["profile_association"] = (
            capo_route53profiles.types.profile_association._deserialize_json(
                data["ProfileAssociation"]
            )
        )
    return out
