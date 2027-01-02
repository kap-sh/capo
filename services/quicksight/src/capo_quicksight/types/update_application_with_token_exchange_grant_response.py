"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateApplicationWithTokenExchangeGrantResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class UpdateApplicationWithTokenExchangeGrantResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateApplicationWithTokenExchangeGrantResponse:
    out: UpdateApplicationWithTokenExchangeGrantResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
