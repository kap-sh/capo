"""Generated from Smithy shape ``com.amazonaws.connect#CreateSecurityProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.security_profile_id


class CreateSecurityProfileResponse(TypedDict, closed=True):
    security_profile_id: NotRequired[
        "capo_connect.types.security_profile_id.SecurityProfileId"
    ]
    """<p>The identifier for the security profle.</p>"""
    security_profile_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the security profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSecurityProfileResponse:
    out: CreateSecurityProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("SecurityProfileId") is not None:
        out["security_profile_id"] = data["SecurityProfileId"]
    if data.get("SecurityProfileArn") is not None:
        out["security_profile_arn"] = data["SecurityProfileArn"]
    return out
