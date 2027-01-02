"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloRollingWindow``."""

from typing_extensions import TypedDict


class SloRollingWindow(TypedDict, closed=True):
    days: "int"
    """The length of the window in days: 1, 7, 28 or 30."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloRollingWindow) -> dict:
    out: dict = {}
    out["days"] = value["days"]
    return out


def _deserialize_cbor(data: dict) -> SloRollingWindow:
    out: SloRollingWindow = {}  # type: ignore[typeddict-item]
    if data.get("days") is not None:
        out["days"] = data["days"]
    else:
        out["days"] = 0
    return out
