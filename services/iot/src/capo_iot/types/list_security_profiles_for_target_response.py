"""Generated from Smithy shape ``com.amazonaws.iot#ListSecurityProfilesForTargetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.security_profile_target_mappings


class ListSecurityProfilesForTargetResponse(TypedDict, closed=True):
    security_profile_target_mappings: NotRequired[
        "capo_iot.types.security_profile_target_mappings.SecurityProfileTargetMappings"
    ]
    """<p>A list of security profiles and their associated targets.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSecurityProfilesForTargetResponse:
    out: ListSecurityProfilesForTargetResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityProfileTargetMappings") is not None:
        import capo_iot.types.security_profile_target_mappings

        out["security_profile_target_mappings"] = (
            capo_iot.types.security_profile_target_mappings._deserialize_json(
                data["securityProfileTargetMappings"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
