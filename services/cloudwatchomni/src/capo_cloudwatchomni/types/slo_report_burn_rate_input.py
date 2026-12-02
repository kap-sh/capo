"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloReportBurnRateInput``."""

from typing_extensions import TypedDict


class SloReportBurnRateInput(TypedDict, closed=True):
    window_minutes: "int"
    """The window in minutes: 10 to 10080 (7 days), a multiple of 5. Defaults to 60."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloReportBurnRateInput) -> dict:
    out: dict = {}
    out["windowMinutes"] = value.get("window_minutes", 60)
    return out


def deserialize_cbor(data: dict) -> SloReportBurnRateInput:
    out: SloReportBurnRateInput = {}  # type: ignore[typeddict-item]
    if data.get("windowMinutes") is not None:
        out["window_minutes"] = data["windowMinutes"]
    else:
        out["window_minutes"] = 60
    return out
