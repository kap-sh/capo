"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceAttributeValue``."""

from typing_extensions import TypedDict


class TraceAttributeValue(TypedDict, closed=True):
    value: "str"
    """The value, as the spans carry it."""
    cases: "int"
    """The number of cases with spans that had this value."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceAttributeValue) -> dict:
    out: dict = {}
    out["value"] = value["value"]
    out["cases"] = value["cases"]
    return out


def deserialize_cbor(data: dict) -> TraceAttributeValue:
    out: TraceAttributeValue = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("cases") is not None:
        out["cases"] = data["cases"]
    else:
        out["cases"] = 0
    return out
