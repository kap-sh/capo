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
def _serialize_json(value: AttachSecurityProfileRequest) -> dict:
    out: dict = {}
    return out
