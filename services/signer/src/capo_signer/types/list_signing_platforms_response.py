"""Generated from Smithy shape ``com.amazonaws.signer#ListSigningPlatformsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.signing_platforms
    import capo_signer.types.string


class ListSigningPlatformsResponse(TypedDict, closed=True):
    platforms: NotRequired["capo_signer.types.signing_platforms.SigningPlatforms"]
    """<p>A list of all platforms that match the request parameters.</p>"""
    next_token: NotRequired["capo_signer.types.string.String"]
    """<p>Value for specifying the next set of paginated results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSigningPlatformsResponse:
    out: ListSigningPlatformsResponse = {}  # type: ignore[typeddict-item]
    if data.get("platforms") is not None:
        import capo_signer.types.signing_platforms

        out["platforms"] = capo_signer.types.signing_platforms._deserialize_json(
            data["platforms"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
