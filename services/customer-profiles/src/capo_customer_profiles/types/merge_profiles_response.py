"""Generated from Smithy shape ``com.amazonaws.customerprofiles#MergeProfilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.message


class MergeProfilesResponse(TypedDict, closed=True):
    message: NotRequired["capo_customer_profiles.types.message.message"]
    """<p>A message that indicates the merge request is complete.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MergeProfilesResponse:
    out: MergeProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
