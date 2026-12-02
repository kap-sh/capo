"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetPlanRecommendationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.alternatives_outcome
    import capo_appmonetization.types.cost_outcome
    import capo_appmonetization.types.plan_options_outcome
    import capo_appmonetization.types.price
    import capo_appmonetization.types.price_range
    import capo_appmonetization.types.pricing_analysis
    import capo_appmonetization.types.pricing_model
    import capo_appmonetization.types.recommendation_confidence
    import capo_appmonetization.types.recommendation_text
    import capo_appmonetization.types.recommendation_verdict
    import capo_appmonetization.types.recommendation_version
    import capo_appmonetization.types.recommended_credit_pack_list
    import capo_appmonetization.types.recommended_plan_list
    import capo_appmonetization.types.rendered_text
    import capo_appmonetization.types.unit_price_list


class GetPlanRecommendationResponse(TypedDict, closed=True):
    pricing_model: "capo_appmonetization.types.pricing_model.PricingModel"
    """The recommended pricing model. Equals the request's `planOptions.pricingModelPreference` when `planOptions.preferenceOutcome` is HONORED."""
    recommended_price: NotRequired["capo_appmonetization.types.price.Price"]
    """Recommended monthly price of the main paid plan, for FLAT and TIERED. When an annual plan is recommended, it is in `plans` with `billingCycle` ANNUAL; this is still the monthly price."""
    recommended_price_range: NotRequired[
        "capo_appmonetization.types.price_range.PriceRange"
    ]
    """Prices whose modeled profit is within a few percent of the best, when the profit curve is flat near its top. `recommendedPrice` is the middle of this range."""
    unit_prices: NotRequired["capo_appmonetization.types.unit_price_list.UnitPriceList"]
    """Price per use of each action, for PER_USE and PER_USE_SPLIT."""
    plans: "capo_appmonetization.types.recommended_plan_list.RecommendedPlanList"
    """The recommended plans. To create them, map each `actionName` to the app's metric ID."""
    credit_packs: "capo_appmonetization.types.recommended_credit_pack_list.RecommendedCreditPackList"
    """One-time credit packs sold alongside the plans. Empty unless the request's `planOptions.creditPackInclusion` was INCLUDE."""
    verdict: "capo_appmonetization.types.recommendation_verdict.RecommendationVerdict"
    """Viability verdict."""
    confidence: (
        "capo_appmonetization.types.recommendation_confidence.RecommendationConfidence"
    )
    """Confidence in the recommendation."""
    confidence_reason: (
        "capo_appmonetization.types.recommendation_text.RecommendationText"
    )
    """Why the confidence is what it is."""
    basis: "capo_appmonetization.types.recommendation_text.RecommendationText"
    """What the price is based on: modeled demand, or, without a value estimate, cost or comparables."""
    costs: "capo_appmonetization.types.cost_outcome.CostOutcome"
    """How the recommended price relates to cost to serve."""
    alternatives: "capo_appmonetization.types.alternatives_outcome.AlternativesOutcome"
    """Which comparable apps were used and which were not."""
    plan_options: "capo_appmonetization.types.plan_options_outcome.PlanOptionsOutcome"
    """What became of the request's `planOptions`: the pricing-model preference, the Free and Max plans and the evaluated plan prices."""
    analysis: "capo_appmonetization.types.pricing_analysis.PricingAnalysis"
    """How the recommendation compares with other pricing models."""
    recommendation_version: (
        "capo_appmonetization.types.recommendation_version.RecommendationVersion"
    )
    """Identifies the recommendation model and benchmark data behind this answer, for support. It changes when either changes."""
    summary: "capo_appmonetization.types.rendered_text.RenderedText"
    """The recommendation as text for the developer: the price, the plans, the reasons and the assumptions behind them."""
    details: "capo_appmonetization.types.rendered_text.RenderedText"
    """The same text as `summary` with a Details section on how the recommendation was worked out, for a developer who asks for details. Some figures appear only in `summary` and `details`."""


# --- restJson1 ser/de ---
def serialize_json(value: GetPlanRecommendationResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.pricing_model

    out["pricingModel"] = capo_appmonetization.types.pricing_model.serialize_json(
        value["pricing_model"]
    )
    if "recommended_price" in value:
        import capo_appmonetization.types.price

        out["recommendedPrice"] = capo_appmonetization.types.price.serialize_json(
            value["recommended_price"]
        )
    if "recommended_price_range" in value:
        import capo_appmonetization.types.price_range

        out["recommendedPriceRange"] = (
            capo_appmonetization.types.price_range.serialize_json(
                value["recommended_price_range"]
            )
        )
    if "unit_prices" in value:
        import capo_appmonetization.types.unit_price_list

        out["unitPrices"] = capo_appmonetization.types.unit_price_list.serialize_json(
            value["unit_prices"]
        )
    import capo_appmonetization.types.recommended_plan_list

    out["plans"] = capo_appmonetization.types.recommended_plan_list.serialize_json(
        value["plans"]
    )
    import capo_appmonetization.types.recommended_credit_pack_list

    out["creditPacks"] = (
        capo_appmonetization.types.recommended_credit_pack_list.serialize_json(
            value["credit_packs"]
        )
    )
    import capo_appmonetization.types.recommendation_verdict

    out["verdict"] = capo_appmonetization.types.recommendation_verdict.serialize_json(
        value["verdict"]
    )
    import capo_appmonetization.types.recommendation_confidence

    out["confidence"] = (
        capo_appmonetization.types.recommendation_confidence.serialize_json(
            value["confidence"]
        )
    )
    out["confidenceReason"] = value["confidence_reason"]
    out["basis"] = value["basis"]
    import capo_appmonetization.types.cost_outcome

    out["costs"] = capo_appmonetization.types.cost_outcome.serialize_json(
        value["costs"]
    )
    import capo_appmonetization.types.alternatives_outcome

    out["alternatives"] = (
        capo_appmonetization.types.alternatives_outcome.serialize_json(
            value["alternatives"]
        )
    )
    import capo_appmonetization.types.plan_options_outcome

    out["planOptions"] = capo_appmonetization.types.plan_options_outcome.serialize_json(
        value["plan_options"]
    )
    import capo_appmonetization.types.pricing_analysis

    out["analysis"] = capo_appmonetization.types.pricing_analysis.serialize_json(
        value["analysis"]
    )
    out["recommendationVersion"] = value["recommendation_version"]
    out["summary"] = value["summary"]
    out["details"] = value["details"]
    return out


def deserialize_json(data: dict) -> GetPlanRecommendationResponse:
    out: GetPlanRecommendationResponse = {}  # type: ignore[typeddict-item]
    if data.get("pricingModel") is not None:
        import capo_appmonetization.types.pricing_model

        out["pricing_model"] = (
            capo_appmonetization.types.pricing_model.deserialize_json(
                data["pricingModel"]
            )
        )
    else:
        import typing

        out["pricing_model"] = typing.cast(
            "capo_appmonetization.types.pricing_model.PricingModel", ""
        )
    if data.get("recommendedPrice") is not None:
        import capo_appmonetization.types.price

        out["recommended_price"] = capo_appmonetization.types.price.deserialize_json(
            data["recommendedPrice"]
        )
    if data.get("recommendedPriceRange") is not None:
        import capo_appmonetization.types.price_range

        out["recommended_price_range"] = (
            capo_appmonetization.types.price_range.deserialize_json(
                data["recommendedPriceRange"]
            )
        )
    if data.get("unitPrices") is not None:
        import capo_appmonetization.types.unit_price_list

        out["unit_prices"] = (
            capo_appmonetization.types.unit_price_list.deserialize_json(
                data["unitPrices"]
            )
        )
    if data.get("plans") is not None:
        import capo_appmonetization.types.recommended_plan_list

        out["plans"] = (
            capo_appmonetization.types.recommended_plan_list.deserialize_json(
                data["plans"]
            )
        )
    else:
        out["plans"] = []
    if data.get("creditPacks") is not None:
        import capo_appmonetization.types.recommended_credit_pack_list

        out["credit_packs"] = (
            capo_appmonetization.types.recommended_credit_pack_list.deserialize_json(
                data["creditPacks"]
            )
        )
    else:
        out["credit_packs"] = []
    if data.get("verdict") is not None:
        import capo_appmonetization.types.recommendation_verdict

        out["verdict"] = (
            capo_appmonetization.types.recommendation_verdict.deserialize_json(
                data["verdict"]
            )
        )
    else:
        import typing

        out["verdict"] = typing.cast(
            "capo_appmonetization.types.recommendation_verdict.RecommendationVerdict",
            "",
        )
    if data.get("confidence") is not None:
        import capo_appmonetization.types.recommendation_confidence

        out["confidence"] = (
            capo_appmonetization.types.recommendation_confidence.deserialize_json(
                data["confidence"]
            )
        )
    else:
        import typing

        out["confidence"] = typing.cast(
            "capo_appmonetization.types.recommendation_confidence.RecommendationConfidence",
            "",
        )
    if data.get("confidenceReason") is not None:
        out["confidence_reason"] = data["confidenceReason"]
    else:
        out["confidence_reason"] = ""
    if data.get("basis") is not None:
        out["basis"] = data["basis"]
    else:
        out["basis"] = ""
    if data.get("costs") is not None:
        import capo_appmonetization.types.cost_outcome

        out["costs"] = capo_appmonetization.types.cost_outcome.deserialize_json(
            data["costs"]
        )
    else:
        raise DeserializationError("GetPlanRecommendationResponse.costs required")
    if data.get("alternatives") is not None:
        import capo_appmonetization.types.alternatives_outcome

        out["alternatives"] = (
            capo_appmonetization.types.alternatives_outcome.deserialize_json(
                data["alternatives"]
            )
        )
    else:
        raise DeserializationError(
            "GetPlanRecommendationResponse.alternatives required"
        )
    if data.get("planOptions") is not None:
        import capo_appmonetization.types.plan_options_outcome

        out["plan_options"] = (
            capo_appmonetization.types.plan_options_outcome.deserialize_json(
                data["planOptions"]
            )
        )
    else:
        raise DeserializationError(
            "GetPlanRecommendationResponse.plan_options required"
        )
    if data.get("analysis") is not None:
        import capo_appmonetization.types.pricing_analysis

        out["analysis"] = capo_appmonetization.types.pricing_analysis.deserialize_json(
            data["analysis"]
        )
    else:
        raise DeserializationError("GetPlanRecommendationResponse.analysis required")
    if data.get("recommendationVersion") is not None:
        out["recommendation_version"] = data["recommendationVersion"]
    else:
        out["recommendation_version"] = ""
    if data.get("summary") is not None:
        out["summary"] = data["summary"]
    else:
        out["summary"] = ""
    if data.get("details") is not None:
        out["details"] = data["details"]
    else:
        out["details"] = ""
    return out


def redact_sensitive(value: GetPlanRecommendationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "confidence_reason" in value:
        out["confidence_reason"] = "*** Sensitive Data Redacted ***"
    if "basis" in value:
        out["basis"] = "*** Sensitive Data Redacted ***"
    if "costs" in value:
        out["costs"] = "*** Sensitive Data Redacted ***"
    if "alternatives" in value:
        out["alternatives"] = "*** Sensitive Data Redacted ***"
    if "plan_options" in value:
        out["plan_options"] = "*** Sensitive Data Redacted ***"
    if "analysis" in value:
        out["analysis"] = "*** Sensitive Data Redacted ***"
    if "summary" in value:
        out["summary"] = "*** Sensitive Data Redacted ***"
    if "details" in value:
        out["details"] = "*** Sensitive Data Redacted ***"
    return out
