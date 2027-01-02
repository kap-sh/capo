"""Generated from Smithy shape ``com.amazonaws.wickr#CreateSecurityGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_wickr.errors import DeserializationError

if TYPE_CHECKING:
    import capo_wickr.types.security_group


class CreateSecurityGroupResponse(TypedDict, closed=True):
    security_group: "capo_wickr.types.security_group.SecurityGroup"
    """<p>The details of the newly created security group, including its ID, name, and settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSecurityGroupResponse:
    out: CreateSecurityGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityGroup") is not None:
        import capo_wickr.types.security_group

        out["security_group"] = capo_wickr.types.security_group._deserialize_json(
            data["securityGroup"]
        )
    else:
        raise DeserializationError(
            "CreateSecurityGroupResponse.security_group required"
        )
    return out
