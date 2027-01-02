"""Generated from Smithy shape ``com.amazonaws.wickr#DeleteNetworkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class DeleteNetworkResponse(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message indicating that the network deletion has been initiated successfully.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteNetworkResponse:
    out: DeleteNetworkResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
