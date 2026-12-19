"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationPriceSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_price_filter_list
    import capo_sagemaker.types.ai_recommendation_price_service_code


class AIRecommendationPriceSource(TypedDict, closed=True):
    service_code: NotRequired[
        "capo_sagemaker.types.ai_recommendation_price_service_code.AIRecommendationPriceServiceCode"
    ]
    """<p>The Price List service code, for example <code>AmazonSageMaker</code>.</p>"""
    filters: NotRequired[
        "capo_sagemaker.types.ai_recommendation_price_filter_list.AIRecommendationPriceFilterList"
    ]
    """<p>The query's filters. Every filter must match for a product to be returned.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendationPriceSource) -> dict:
    out: dict = {}
    if "service_code" in value:
        out["ServiceCode"] = value["service_code"]
    if "filters" in value:
        import capo_sagemaker.types.ai_recommendation_price_filter_list

        out["Filters"] = (
            capo_sagemaker.types.ai_recommendation_price_filter_list.serialize_aws_json_1_1(
                value["filters"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> AIRecommendationPriceSource:
    out: AIRecommendationPriceSource = {}  # type: ignore[typeddict-item]
    if data.get("ServiceCode") is not None:
        out["service_code"] = data["ServiceCode"]
    if data.get("Filters") is not None:
        import capo_sagemaker.types.ai_recommendation_price_filter_list

        out["filters"] = (
            capo_sagemaker.types.ai_recommendation_price_filter_list.deserialize_aws_json_1_1(
                data["Filters"]
            )
        )
    return out
