"""Generated from Smithy shape ``com.amazonaws.iot#AttachSecurityProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.security_profile_name
    import capo_iot.types.security_profile_target_arn


class AttachSecurityProfileRequest(TypedDict, closed=True):
    security_profile_name: "capo_iot.types.security_profile_name.SecurityProfileName"
    """<p>The security profile that is attached.</p>"""
    security_profile_target_arn: (
        "capo_iot.types.security_profile_target_arn.SecurityProfileTargetArn"
    )
    """<p>The ARN of the target (thing group) to which the security profile is attached.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AttachSecurityProfileRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> AttachSecurityProfileRequest:
    out: AttachSecurityProfileRequest = {}  # type: ignore[typeddict-item]
    if data.get("securityProfileName") is not None:
        out["security_profile_name"] = data["securityProfileName"]
    else:
        out["security_profile_name"] = ""
    if data.get("securityProfileTargetArn") is not None:
        out["security_profile_target_arn"] = data["securityProfileTargetArn"]
    else:
        out["security_profile_target_arn"] = ""
    return out
