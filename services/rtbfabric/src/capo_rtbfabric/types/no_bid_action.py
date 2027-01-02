"""Generated from Smithy shape ``com.amazonaws.rtbfabric#NoBidAction``."""

from typing_extensions import NotRequired, TypedDict


class NoBidAction(TypedDict, closed=True):
    no_bid_reason_code: NotRequired["int"]
    """<p>The reason code for the no bid action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NoBidAction) -> dict:
    out: dict = {}
    if "no_bid_reason_code" in value:
        out["noBidReasonCode"] = value["no_bid_reason_code"]
    return out


def _deserialize_json(data: dict) -> NoBidAction:
    out: NoBidAction = {}  # type: ignore[typeddict-item]
    if data.get("noBidReasonCode") is not None:
        out["no_bid_reason_code"] = data["noBidReasonCode"]
    return out
