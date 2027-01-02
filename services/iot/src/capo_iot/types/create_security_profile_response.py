"""Generated from Smithy shape ``com.amazonaws.iot#CreateSecurityProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.security_profile_arn
    import capo_iot.types.security_profile_name


class CreateSecurityProfileResponse(TypedDict, closed=True):
    security_profile_name: NotRequired[
        "capo_iot.types.security_profile_name.SecurityProfileName"
    ]
    """<p>The name you gave to the security profile.</p>"""
    security_profile_arn: NotRequired[
        "capo_iot.types.security_profile_arn.SecurityProfileArn"
    ]
    """<p>The ARN of the security profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSecurityProfileResponse:
    out: CreateSecurityProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityProfileName") is not None:
        out["security_profile_name"] = data["securityProfileName"]
    if data.get("securityProfileArn") is not None:
        out["security_profile_arn"] = data["securityProfileArn"]
    return out
