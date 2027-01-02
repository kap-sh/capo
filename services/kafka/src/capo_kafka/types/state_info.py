"""Generated from Smithy shape ``com.amazonaws.kafka#StateInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class StateInfo(TypedDict, closed=True):
    code: NotRequired["capo_kafka.types.__string.__string"]
    message: NotRequired["capo_kafka.types.__string.__string"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StateInfo:
    out: StateInfo = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
