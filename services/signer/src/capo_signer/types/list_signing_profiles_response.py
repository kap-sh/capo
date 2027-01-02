"""Generated from Smithy shape ``com.amazonaws.signer#ListSigningProfilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.next_token
    import capo_signer.types.signing_profiles


class ListSigningProfilesResponse(TypedDict, closed=True):
    profiles: NotRequired["capo_signer.types.signing_profiles.SigningProfiles"]
    """<p>A list of profiles that are available in the AWS account. This includes profiles with the status of <code>CANCELED</code> if the <code>includeCanceled</code> parameter is set to <code>true</code>.</p>"""
    next_token: NotRequired["capo_signer.types.next_token.NextToken"]
    """<p>Value for specifying the next set of paginated results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSigningProfilesResponse:
    out: ListSigningProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("profiles") is not None:
        import capo_signer.types.signing_profiles

        out["profiles"] = capo_signer.types.signing_profiles._deserialize_json(
            data["profiles"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
