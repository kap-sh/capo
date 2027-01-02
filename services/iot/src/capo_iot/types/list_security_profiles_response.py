"""Generated from Smithy shape ``com.amazonaws.iot#ListSecurityProfilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.security_profile_identifiers


class ListSecurityProfilesResponse(TypedDict, closed=True):
    security_profile_identifiers: NotRequired[
        "capo_iot.types.security_profile_identifiers.SecurityProfileIdentifiers"
    ]
    """<p>A list of security profile identifiers (names and ARNs).</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSecurityProfilesResponse:
    out: ListSecurityProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityProfileIdentifiers") is not None:
        import capo_iot.types.security_profile_identifiers

        out["security_profile_identifiers"] = (
            capo_iot.types.security_profile_identifiers._deserialize_json(
                data["securityProfileIdentifiers"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
