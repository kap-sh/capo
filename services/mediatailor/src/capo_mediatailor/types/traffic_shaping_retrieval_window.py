"""Generated from Smithy shape ``com.amazonaws.mediatailor#TrafficShapingRetrievalWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__integer


class TrafficShapingRetrievalWindow(TypedDict, closed=True):
    retrieval_window_duration_seconds: NotRequired[
        "capo_mediatailor.types.__integer.__integer"
    ]
    """<p>The amount of time, in seconds, that MediaTailor spreads prefetch requests to the ADS. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TrafficShapingRetrievalWindow) -> dict:
    out: dict = {}
    if "retrieval_window_duration_seconds" in value:
        out["RetrievalWindowDurationSeconds"] = value[
            "retrieval_window_duration_seconds"
        ]
    return out


def _deserialize_json(data: dict) -> TrafficShapingRetrievalWindow:
    out: TrafficShapingRetrievalWindow = {}  # type: ignore[typeddict-item]
    if data.get("RetrievalWindowDurationSeconds") is not None:
        out["retrieval_window_duration_seconds"] = data[
            "RetrievalWindowDurationSeconds"
        ]
    return out
