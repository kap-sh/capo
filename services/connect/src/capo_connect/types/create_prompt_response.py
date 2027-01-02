"""Generated from Smithy shape ``com.amazonaws.connect#CreatePromptResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.prompt_id


class CreatePromptResponse(TypedDict, closed=True):
    prompt_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the prompt.</p>"""
    prompt_id: NotRequired["capo_connect.types.prompt_id.PromptId"]
    """<p>A unique identifier for the prompt.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePromptResponse:
    out: CreatePromptResponse = {}  # type: ignore[typeddict-item]
    if data.get("PromptARN") is not None:
        out["prompt_arn"] = data["PromptARN"]
    if data.get("PromptId") is not None:
        out["prompt_id"] = data["PromptId"]
    return out
