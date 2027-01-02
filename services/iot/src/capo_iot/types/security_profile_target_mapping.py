"""Generated from Smithy shape ``com.amazonaws.iot#SecurityProfileTargetMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.security_profile_identifier
    import capo_iot.types.security_profile_target


class SecurityProfileTargetMapping(TypedDict, closed=True):
    security_profile_identifier: NotRequired[
        "capo_iot.types.security_profile_identifier.SecurityProfileIdentifier"
    ]
    """<p>Information that identifies the security profile.</p>"""
    target: NotRequired["capo_iot.types.security_profile_target.SecurityProfileTarget"]
    """<p>Information about the target (thing group) associated with the security profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SecurityProfileTargetMapping:
    out: SecurityProfileTargetMapping = {}  # type: ignore[typeddict-item]
    if data.get("securityProfileIdentifier") is not None:
        import capo_iot.types.security_profile_identifier

        out["security_profile_identifier"] = (
            capo_iot.types.security_profile_identifier._deserialize_json(
                data["securityProfileIdentifier"]
            )
        )
    if data.get("target") is not None:
        import capo_iot.types.security_profile_target

        out["target"] = capo_iot.types.security_profile_target._deserialize_json(
            data["target"]
        )
    return out
