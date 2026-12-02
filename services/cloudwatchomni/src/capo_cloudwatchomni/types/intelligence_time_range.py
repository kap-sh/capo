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
def serialize_cbor(value: IntelligenceTimeRange) -> dict:
    out: dict = {}
    if "start" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["start"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
            value["start"]
        )
    if "end" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["end"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
            value["end"]
        )
    return out


def deserialize_cbor(data: dict) -> IntelligenceTimeRange:
    out: IntelligenceTimeRange = {}  # type: ignore[typeddict-item]
    if data.get("start") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["start"] = capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
            data["start"]
        )
    if data.get("end") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["end"] = capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
            data["end"]
        )
    return out
