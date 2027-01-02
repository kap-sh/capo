"""Generated from Smithy shape ``com.amazonaws.mediaconnect#CreateFlowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.flow


class CreateFlowResponse(TypedDict, closed=True):
    flow: NotRequired["capo_mediaconnect.types.flow.Flow"]
    """<p> The flow that you created. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFlowResponse:
    out: CreateFlowResponse = {}  # type: ignore[typeddict-item]
    if data.get("flow") is not None:
        import capo_mediaconnect.types.flow

        out["flow"] = capo_mediaconnect.types.flow._deserialize_json(data["flow"])
    return out
