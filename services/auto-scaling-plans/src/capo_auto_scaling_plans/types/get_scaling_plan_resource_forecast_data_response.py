"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#GetScalingPlanResourceForecastDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling_plans.types.datapoints


class GetScalingPlanResourceForecastDataResponse(TypedDict, closed=True):
    datapoints: "capo_auto_scaling_plans.types.datapoints.Datapoints"
    """<p>The data points to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetScalingPlanResourceForecastDataResponse:
    out: GetScalingPlanResourceForecastDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("Datapoints") is not None:
        import capo_auto_scaling_plans.types.datapoints

        out["datapoints"] = (
            capo_auto_scaling_plans.types.datapoints._deserialize_aws_json_1_1(
                data["Datapoints"]
            )
        )
    else:
        out["datapoints"] = []
    return out
