"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TelemetrySample``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.telemetry_sample_text


class TelemetrySample(TypedDict, closed=True):
    recorded_at: NotRequired["datetime.datetime"]
    """Time the sample was recorded. Absent for log samples — the service does not store a per-line time, so the member is omitted. Present when a sample type records one."""
    message: "capo_cloudwatchomni.types.telemetry_sample_text.TelemetrySampleText"
    """The sample text, as it was recorded."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TelemetrySample) -> dict:
    out: dict = {}
    if "recorded_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["recordedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
            value["recorded_at"]
        )
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> TelemetrySample:
    out: TelemetrySample = {}  # type: ignore[typeddict-item]
    if data.get("recordedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["recorded_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["recordedAt"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


def redact_sensitive(value: TelemetrySample) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    return out
