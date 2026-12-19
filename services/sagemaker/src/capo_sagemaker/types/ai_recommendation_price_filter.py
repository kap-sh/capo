"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationPriceFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_price_filter_field
    import capo_sagemaker.types.ai_recommendation_price_filter_value


class AIRecommendationPriceFilter(TypedDict, closed=True):
    field: NotRequired[
        "capo_sagemaker.types.ai_recommendation_price_filter_field.AIRecommendationPriceFilterField"
    ]
    """<p>The product attribute, for example <code>regionCode</code> or <code>instanceName</code>.</p>"""
    value: NotRequired[
        "capo_sagemaker.types.ai_recommendation_price_filter_value.AIRecommendationPriceFilterValue"
    ]
    """<p>The attribute's value, for example <code>us-west-2</code> or <code>ml.g6e.12xlarge</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendationPriceFilter) -> dict:
    out: dict = {}
    if "field" in value:
        out["Field"] = value["field"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AIRecommendationPriceFilter:
    out: AIRecommendationPriceFilter = {}  # type: ignore[typeddict-item]
    if data.get("Field") is not None:
        out["field"] = data["Field"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
