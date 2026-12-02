"""Generated from Smithy shape ``com.amazonaws.appmonetization#UpdateMetricResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.metric


class UpdateMetricResponse(TypedDict, closed=True):
    metric: "capo_appmonetization.types.metric.Metric"
    """The updated metric."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateMetricResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.metric

    out["metric"] = capo_appmonetization.types.metric.serialize_json(value["metric"])
    return out


def deserialize_json(data: dict) -> UpdateMetricResponse:
    out: UpdateMetricResponse = {}  # type: ignore[typeddict-item]
    if data.get("metric") is not None:
        import capo_appmonetization.types.metric

        out["metric"] = capo_appmonetization.types.metric.deserialize_json(
            data["metric"]
        )
    else:
        raise DeserializationError("UpdateMetricResponse.metric required")
    return out
