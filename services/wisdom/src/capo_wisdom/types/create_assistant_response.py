"""Generated from Smithy shape ``com.amazonaws.wisdom#CreateAssistantResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.assistant_data


class CreateAssistantResponse(TypedDict, closed=True):
    assistant: NotRequired["capo_wisdom.types.assistant_data.AssistantData"]
    """<p>Information about the assistant.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAssistantResponse:
    out: CreateAssistantResponse = {}  # type: ignore[typeddict-item]
    if data.get("assistant") is not None:
        import capo_wisdom.types.assistant_data

        out["assistant"] = capo_wisdom.types.assistant_data._deserialize_json(
            data["assistant"]
        )
    return out
