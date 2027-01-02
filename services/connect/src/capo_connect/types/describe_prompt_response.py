"""Generated from Smithy shape ``com.amazonaws.connect#DescribePromptResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.prompt


class DescribePromptResponse(TypedDict, closed=True):
    prompt: NotRequired["capo_connect.types.prompt.Prompt"]
    """<p>Information about the prompt.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribePromptResponse:
    out: DescribePromptResponse = {}  # type: ignore[typeddict-item]
    if data.get("Prompt") is not None:
        import capo_connect.types.prompt

        out["prompt"] = capo_connect.types.prompt._deserialize_json(data["Prompt"])
    return out
