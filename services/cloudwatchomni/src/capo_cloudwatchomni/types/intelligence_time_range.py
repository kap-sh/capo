"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceTimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class IntelligenceTimeRange(TypedDict, closed=True):
    start: NotRequired["datetime.datetime"]
    """The inclusive start of the range."""
    end: NotRequired["datetime.datetime"]
    """The inclusive end of the range."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntelligenceTimeRange) -> dict:
    out: dict = {}
    if "start" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["start"] = capo_cloudwatchomni.types._prelude.timestamp._serialize_cbor(
            value["start"]
        )
    if "end" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["end"] = capo_cloudwatchomni.types._prelude.timestamp._serialize_cbor(
            value["end"]
        )
    return out
