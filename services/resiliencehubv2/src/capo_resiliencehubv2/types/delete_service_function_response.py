"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DeleteServiceFunctionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.entity_id


class DeleteServiceFunctionResponse(TypedDict, closed=True):
    service_function_id: NotRequired["capo_resiliencehubv2.types.entity_id.EntityId"]
    """<p>The identifier of the deleted service function.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteServiceFunctionResponse:
    out: DeleteServiceFunctionResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceFunctionId") is not None:
        out["service_function_id"] = data["serviceFunctionId"]
    return out
