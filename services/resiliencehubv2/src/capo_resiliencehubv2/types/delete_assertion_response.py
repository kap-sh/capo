"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DeleteAssertionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.uuid


class DeleteAssertionResponse(TypedDict, closed=True):
    assertion_id: NotRequired["capo_resiliencehubv2.types.uuid.Uuid"]
    """<p>The unique identifier of the deleted assertion.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteAssertionResponse:
    out: DeleteAssertionResponse = {}  # type: ignore[typeddict-item]
    if data.get("assertionId") is not None:
        out["assertion_id"] = data["assertionId"]
    return out
