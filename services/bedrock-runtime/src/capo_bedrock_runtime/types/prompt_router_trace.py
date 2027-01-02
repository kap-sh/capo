"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#PromptRouterTrace``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.invoked_model_id


class PromptRouterTrace(TypedDict, closed=True):
    invoked_model_id: NotRequired[
        "capo_bedrock_runtime.types.invoked_model_id.InvokedModelId"
    ]
    """<p>The ID of the invoked model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PromptRouterTrace:
    out: PromptRouterTrace = {}  # type: ignore[typeddict-item]
    if data.get("invokedModelId") is not None:
        out["invoked_model_id"] = data["invokedModelId"]
    return out
