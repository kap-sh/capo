"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#MetricEvidenceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.metric_count_drop
    import capo_cloudwatchomni.types.metric_signal_loss
    import capo_cloudwatchomni.types.metric_signal_onset


class MetricEvidenceDetails(TypedDict, closed=True):
    signal_loss: NotRequired[
        "capo_cloudwatchomni.types.metric_signal_loss.MetricSignalLoss"
    ]
    """Present when the metric stopped reporting."""
    signal_onset: NotRequired[
        "capo_cloudwatchomni.types.metric_signal_onset.MetricSignalOnset"
    ]
    """Present when the metric resumed reporting after an absence."""
    count_drop: NotRequired[
        "capo_cloudwatchomni.types.metric_count_drop.MetricCountDrop"
    ]
    """Present when the metric's event volume fell away."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MetricEvidenceDetails) -> dict:
    out: dict = {}
    if "signal_loss" in value:
        import capo_cloudwatchomni.types.metric_signal_loss

        out["signalLoss"] = capo_cloudwatchomni.types.metric_signal_loss.serialize_cbor(
            value["signal_loss"]
        )
    if "signal_onset" in value:
        import capo_cloudwatchomni.types.metric_signal_onset

        out["signalOnset"] = (
            capo_cloudwatchomni.types.metric_signal_onset.serialize_cbor(
                value["signal_onset"]
            )
        )
    if "count_drop" in value:
        import capo_cloudwatchomni.types.metric_count_drop

        out["countDrop"] = capo_cloudwatchomni.types.metric_count_drop.serialize_cbor(
            value["count_drop"]
        )
    return out


def deserialize_cbor(data: dict) -> MetricEvidenceDetails:
    out: MetricEvidenceDetails = {}  # type: ignore[typeddict-item]
    if data.get("signalLoss") is not None:
        import capo_cloudwatchomni.types.metric_signal_loss

        out["signal_loss"] = (
            capo_cloudwatchomni.types.metric_signal_loss.deserialize_cbor(
                data["signalLoss"]
            )
        )
    if data.get("signalOnset") is not None:
        import capo_cloudwatchomni.types.metric_signal_onset

        out["signal_onset"] = (
            capo_cloudwatchomni.types.metric_signal_onset.deserialize_cbor(
                data["signalOnset"]
            )
        )
    if data.get("countDrop") is not None:
        import capo_cloudwatchomni.types.metric_count_drop

        out["count_drop"] = (
            capo_cloudwatchomni.types.metric_count_drop.deserialize_cbor(
                data["countDrop"]
            )
        )
    return out
