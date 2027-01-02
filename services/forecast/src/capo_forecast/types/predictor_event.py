"""Generated from Smithy shape ``com.amazonaws.forecast#PredictorEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.detail
    import capo_forecast.types.timestamp


class PredictorEvent(TypedDict, closed=True):
    detail: NotRequired["capo_forecast.types.detail.Detail"]
    """<p>The type of event. For example, <code>Retrain</code>. A retraining event denotes the timepoint when a predictor was retrained. Any monitor results from before the <code>Datetime</code> are from the previous predictor. Any new metrics are for the newly retrained predictor.</p>"""
    datetime: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The timestamp for when the event occurred.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PredictorEvent:
    out: PredictorEvent = {}  # type: ignore[typeddict-item]
    if data.get("Detail") is not None:
        out["detail"] = data["Detail"]
    if data.get("Datetime") is not None:
        import capo_forecast.types.timestamp

        out["datetime"] = capo_forecast.types.timestamp._deserialize_aws_json_1_1(
            data["Datetime"]
        )
    return out
