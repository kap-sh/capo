"""Generated from Smithy shape ``com.amazonaws.devopsagent#SendMessageJsonDelta``."""

from typing_extensions import NotRequired, TypedDict


class SendMessageJsonDelta(TypedDict, closed=True):
    partial_json: NotRequired["str"]
    """<p>Partial JSON string</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendMessageJsonDelta:
    out: SendMessageJsonDelta = {}  # type: ignore[typeddict-item]
    if data.get("partialJson") is not None:
        out["partial_json"] = data["partialJson"]
    return out
