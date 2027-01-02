"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateMetricResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.metric


class CreateMetricResponse(TypedDict, closed=True):
    metric: "capo_appmonetization.types.metric.Metric"
    """The newly created metric, in the app's draft. It goes live on the next app-level PublishDraft."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateMetricResponse:
    out: CreateMetricResponse = {}  # type: ignore[typeddict-item]
    if data.get("metric") is not None:
        import capo_appmonetization.types.metric

        out["metric"] = capo_appmonetization.types.metric._deserialize_json(
            data["metric"]
        )
    else:
        raise DeserializationError("CreateMetricResponse.metric required")
    return out
