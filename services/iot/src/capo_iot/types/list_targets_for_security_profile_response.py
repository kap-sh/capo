"""Generated from Smithy shape ``com.amazonaws.iot#ListTargetsForSecurityProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.security_profile_targets


class ListTargetsForSecurityProfileResponse(TypedDict, closed=True):
    security_profile_targets: NotRequired[
        "capo_iot.types.security_profile_targets.SecurityProfileTargets"
    ]
    """<p>The thing groups to which the security profile is attached.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTargetsForSecurityProfileResponse:
    out: ListTargetsForSecurityProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityProfileTargets") is not None:
        import capo_iot.types.security_profile_targets

        out["security_profile_targets"] = (
            capo_iot.types.security_profile_targets._deserialize_json(
                data["securityProfileTargets"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
