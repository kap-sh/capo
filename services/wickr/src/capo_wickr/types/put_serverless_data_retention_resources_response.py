"""Generated from Smithy shape ``com.amazonaws.wickr#PutServerlessDataRetentionResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class PutServerlessDataRetentionResourcesResponse(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message indicating the result of the operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutServerlessDataRetentionResourcesResponse) -> dict:
    out: dict = {}
    if "message" in value:
        out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> PutServerlessDataRetentionResourcesResponse:
    out: PutServerlessDataRetentionResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
