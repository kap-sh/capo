"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetMetricResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.metric


class GetMetricResponse(TypedDict, closed=True):
    metric: "capo_appmonetization.types.metric.Metric"
    """The requested metric."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMetricResponse:
    out: GetMetricResponse = {}  # type: ignore[typeddict-item]
    if data.get("metric") is not None:
        import capo_appmonetization.types.metric

        out["metric"] = capo_appmonetization.types.metric._deserialize_json(
            data["metric"]
        )
    else:
        raise DeserializationError("GetMetricResponse.metric required")
    return out
