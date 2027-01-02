"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#MetricCountDrop``."""

from typing_extensions import NotRequired, TypedDict


class MetricCountDrop(TypedDict, closed=True):
    zero_count: NotRequired["int"]
    """Buckets in the examined window that reported exactly zero, out of `measurement.sampleCount`."""
    tail_probability: NotRequired["float"]
    """Probability of seeing this many zero buckets under the learned zero rate."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> MetricCountDrop:
    out: MetricCountDrop = {}  # type: ignore[typeddict-item]
    if data.get("zeroCount") is not None:
        out["zero_count"] = data["zeroCount"]
    if data.get("tailProbability") is not None:
        out["tail_probability"] = float(data["tailProbability"])
    return out
