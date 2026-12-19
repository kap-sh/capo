"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationEstimatedCost``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_cost_value
    import capo_sagemaker.types.ai_recommendation_currency
    import capo_sagemaker.types.ai_recommendation_price_source


class AIRecommendationEstimatedCost(TypedDict, closed=True):
    hourly_price: NotRequired[
        "capo_sagemaker.types.ai_recommendation_cost_value.AIRecommendationCostValue"
    ]
    """<p>The price of the whole deployment per hour: the instance price times <code>InstanceCount</code>.</p>"""
    cost_per_million_tokens: NotRequired[
        "capo_sagemaker.types.ai_recommendation_cost_value.AIRecommendationCostValue"
    ]
    """<p>The cost of one million output tokens at the deployment's measured output token rate, at the load the recommendation was judged at.</p>"""
    currency: NotRequired[
        "capo_sagemaker.types.ai_recommendation_currency.AIRecommendationCurrency"
    ]
    """<p> <code>HourlyPrice</code> and <code>CostPerMillionTokens</code> are in this currency.</p>"""
    price_source: NotRequired[
        "capo_sagemaker.types.ai_recommendation_price_source.AIRecommendationPriceSource"
    ]
    """<p>The Amazon Web Services Price List query that returns the price used.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendationEstimatedCost) -> dict:
    out: dict = {}
    if "hourly_price" in value:
        out["HourlyPrice"] = (
            "NaN"
            if value["hourly_price"] != value["hourly_price"]
            else "Infinity"
            if value["hourly_price"] == float("inf")
            else "-Infinity"
            if value["hourly_price"] == float("-inf")
            else value["hourly_price"]
        )
    if "cost_per_million_tokens" in value:
        out["CostPerMillionTokens"] = (
            "NaN"
            if value["cost_per_million_tokens"] != value["cost_per_million_tokens"]
            else "Infinity"
            if value["cost_per_million_tokens"] == float("inf")
            else "-Infinity"
            if value["cost_per_million_tokens"] == float("-inf")
            else value["cost_per_million_tokens"]
        )
    if "currency" in value:
        import capo_sagemaker.types.ai_recommendation_currency

        out["Currency"] = (
            capo_sagemaker.types.ai_recommendation_currency.serialize_aws_json_1_1(
                value["currency"]
            )
        )
    if "price_source" in value:
        import capo_sagemaker.types.ai_recommendation_price_source

        out["PriceSource"] = (
            capo_sagemaker.types.ai_recommendation_price_source.serialize_aws_json_1_1(
                value["price_source"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> AIRecommendationEstimatedCost:
    out: AIRecommendationEstimatedCost = {}  # type: ignore[typeddict-item]
    if data.get("HourlyPrice") is not None:
        out["hourly_price"] = float(data["HourlyPrice"])
    if data.get("CostPerMillionTokens") is not None:
        out["cost_per_million_tokens"] = float(data["CostPerMillionTokens"])
    if data.get("Currency") is not None:
        import capo_sagemaker.types.ai_recommendation_currency

        out["currency"] = (
            capo_sagemaker.types.ai_recommendation_currency.deserialize_aws_json_1_1(
                data["Currency"]
            )
        )
    if data.get("PriceSource") is not None:
        import capo_sagemaker.types.ai_recommendation_price_source

        out["price_source"] = (
            capo_sagemaker.types.ai_recommendation_price_source.deserialize_aws_json_1_1(
                data["PriceSource"]
            )
        )
    return out
