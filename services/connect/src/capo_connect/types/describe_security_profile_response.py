"""Generated from Smithy shape ``com.amazonaws.connect#DescribeSecurityProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.security_profile


class DescribeSecurityProfileResponse(TypedDict, closed=True):
    security_profile: NotRequired["capo_connect.types.security_profile.SecurityProfile"]
    """<p>The security profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSecurityProfileResponse:
    out: DescribeSecurityProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("SecurityProfile") is not None:
        import capo_connect.types.security_profile

        out["security_profile"] = capo_connect.types.security_profile._deserialize_json(
            data["SecurityProfile"]
        )
    return out
