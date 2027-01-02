"""Generated from Smithy shape ``com.amazonaws.wickr#GetSecurityGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_wickr.errors import DeserializationError

if TYPE_CHECKING:
    import capo_wickr.types.security_group


class GetSecurityGroupResponse(TypedDict, closed=True):
    security_group: "capo_wickr.types.security_group.SecurityGroup"
    """<p>The detailed information about the security group, including all its settings and member counts.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSecurityGroupResponse:
    out: GetSecurityGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityGroup") is not None:
        import capo_wickr.types.security_group

        out["security_group"] = capo_wickr.types.security_group._deserialize_json(
            data["securityGroup"]
        )
    else:
        raise DeserializationError("GetSecurityGroupResponse.security_group required")
    return out
