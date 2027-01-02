"""Generated from Smithy shape ``com.amazonaws.qconnect#AssistantCapabilityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.assistant_capability_type


class AssistantCapabilityConfiguration(TypedDict, closed=True):
    type: NotRequired[
        "capo_qconnect.types.assistant_capability_type.AssistantCapabilityType"
    ]
    """<p>The type of Amazon Q in Connect assistant capability. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssistantCapabilityConfiguration:
    out: AssistantCapabilityConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    return out
