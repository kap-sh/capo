"""Generated from Smithy shape ``com.amazonaws.internetmonitor#RoundTripTime``."""

from typing_extensions import NotRequired, TypedDict


class RoundTripTime(TypedDict, closed=True):
    p50: NotRequired["float"]
    """<p>RTT at the 50th percentile (p50).</p>"""
    p90: NotRequired["float"]
    """<p>RTT at the 90th percentile (p90). </p>"""
    p95: NotRequired["float"]
    """<p>RTT at the 95th percentile (p95). </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoundTripTime:
    out: RoundTripTime = {}  # type: ignore[typeddict-item]
    if data.get("P50") is not None:
        out["p50"] = float(data["P50"])
    if data.get("P90") is not None:
        out["p90"] = float(data["P90"])
    if data.get("P95") is not None:
        out["p95"] = float(data["P95"])
    return out
