"""Generated from Smithy shape ``com.amazonaws.personalize#AutoMLConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn_list
    import capo_personalize.types.metric_name


class AutoMLConfig(TypedDict, closed=True):
    metric_name: NotRequired["capo_personalize.types.metric_name.MetricName"]
    """<p>The metric to optimize.</p>"""
    recipe_list: NotRequired["capo_personalize.types.arn_list.ArnList"]
    """<p>The list of candidate recipes.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoMLConfig) -> dict:
    out: dict = {}
    if "metric_name" in value:
        out["metricName"] = value["metric_name"]
    if "recipe_list" in value:
        import capo_personalize.types.arn_list

        out["recipeList"] = capo_personalize.types.arn_list._serialize_aws_json_1_1(
            value["recipe_list"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AutoMLConfig:
    out: AutoMLConfig = {}  # type: ignore[typeddict-item]
    if data.get("metricName") is not None:
        out["metric_name"] = data["metricName"]
    if data.get("recipeList") is not None:
        import capo_personalize.types.arn_list

        out["recipe_list"] = capo_personalize.types.arn_list._deserialize_aws_json_1_1(
            data["recipeList"]
        )
    return out
