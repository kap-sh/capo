"""Generated from Smithy shape ``com.amazonaws.forecast#ReferencePredictorSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn
    import capo_forecast.types.state


class ReferencePredictorSummary(TypedDict, closed=True):
    arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The ARN of the reference predictor.</p>"""
    state: NotRequired["capo_forecast.types.state.State"]
    """<p>Whether the reference predictor is <code>Active</code> or <code>Deleted</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReferencePredictorSummary:
    out: ReferencePredictorSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("State") is not None:
        import capo_forecast.types.state

        out["state"] = capo_forecast.types.state._deserialize_aws_json_1_1(
            data["State"]
        )
    return out
