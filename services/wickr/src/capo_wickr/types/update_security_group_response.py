"""Generated from Smithy shape ``com.amazonaws.wickr#UpdateSecurityGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_wickr.errors import DeserializationError

if TYPE_CHECKING:
    import capo_wickr.types.security_group


class UpdateSecurityGroupResponse(TypedDict, closed=True):
    security_group: "capo_wickr.types.security_group.SecurityGroup"
    """<p>The updated security group details, including the new settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateSecurityGroupResponse:
    out: UpdateSecurityGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityGroup") is not None:
        import capo_wickr.types.security_group

        out["security_group"] = capo_wickr.types.security_group._deserialize_json(
            data["securityGroup"]
        )
    else:
        raise DeserializationError(
            "UpdateSecurityGroupResponse.security_group required"
        )
    return out
