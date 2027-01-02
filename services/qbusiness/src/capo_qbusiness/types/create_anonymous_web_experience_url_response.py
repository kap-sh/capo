"""Generated from Smithy shape ``com.amazonaws.qbusiness#CreateAnonymousWebExperienceUrlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.url


class CreateAnonymousWebExperienceUrlResponse(TypedDict, closed=True):
    anonymous_url: NotRequired["capo_qbusiness.types.url.Url"]
    """<p>The unique URL for accessing the web experience.</p> <important> <p>This URL can only be used once and must be used within 5 minutes after it's generated.</p> </important>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAnonymousWebExperienceUrlResponse:
    out: CreateAnonymousWebExperienceUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("anonymousUrl") is not None:
        out["anonymous_url"] = data["anonymousUrl"]
    return out
