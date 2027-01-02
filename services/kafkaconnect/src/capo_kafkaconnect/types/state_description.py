"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#StateDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string


class StateDescription(TypedDict, closed=True):
    code: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>A code that describes the state of a resource.</p>"""
    message: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>A message that describes the state of a resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StateDescription:
    out: StateDescription = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
