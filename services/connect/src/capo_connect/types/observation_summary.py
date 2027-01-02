"""Generated from Smithy shape ``com.amazonaws.connect#ObservationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.count


class ObservationSummary(TypedDict, closed=True):
    total_observations: NotRequired["capo_connect.types.count.Count"]
    """<p>The total number of observations in the test case.</p>"""
    observations_passed: NotRequired["capo_connect.types.count.Count"]
    """<p>The number of observations that passed during execution.</p>"""
    observations_failed: NotRequired["capo_connect.types.count.Count"]
    """<p>The number of observations that failed during execution.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ObservationSummary:
    out: ObservationSummary = {}  # type: ignore[typeddict-item]
    if data.get("TotalObservations") is not None:
        out["total_observations"] = data["TotalObservations"]
    if data.get("ObservationsPassed") is not None:
        out["observations_passed"] = data["ObservationsPassed"]
    if data.get("ObservationsFailed") is not None:
        out["observations_failed"] = data["ObservationsFailed"]
    return out
