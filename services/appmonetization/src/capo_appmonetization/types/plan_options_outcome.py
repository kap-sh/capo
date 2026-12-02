"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanOptionsOutcome``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.evaluated_plan_price_list
    import capo_appmonetization.types.free_tier_outcome
    import capo_appmonetization.types.max_tier_outcome
    import capo_appmonetization.types.pricing_preference_outcome


class PlanOptionsOutcome(TypedDict, closed=True):
    preference_outcome: (
        "capo_appmonetization.types.pricing_preference_outcome.PricingPreferenceOutcome"
    )
    """Whether the request's `planOptions.pricingModelPreference` was used."""
    free_tier: NotRequired[
        "capo_appmonetization.types.free_tier_outcome.FreeTierOutcome"
    ]
    """The Free plan's modeled outcome, or the free trial suggested instead of it."""
    max_tier: NotRequired["capo_appmonetization.types.max_tier_outcome.MaxTierOutcome"]
    """The Max plan's modeled outcome. On the default menu for CONSUMER and PROSUMER; for ENTERPRISE only when the request's `planOptions.maxTierInclusion` is INCLUDE."""
    evaluated_plan_prices: (
        "capo_appmonetization.types.evaluated_plan_price_list.EvaluatedPlanPriceList"
    )
    """Modeled outcome of each price in the request's `planOptions.planPrices`."""


# --- restJson1 ser/de ---
def serialize_json(value: PlanOptionsOutcome) -> dict:
    out: dict = {}
    import capo_appmonetization.types.pricing_preference_outcome

    out["preferenceOutcome"] = (
        capo_appmonetization.types.pricing_preference_outcome.serialize_json(
            value["preference_outcome"]
        )
    )
    if "free_tier" in value:
        import capo_appmonetization.types.free_tier_outcome

        out["freeTier"] = capo_appmonetization.types.free_tier_outcome.serialize_json(
            value["free_tier"]
        )
    if "max_tier" in value:
        import capo_appmonetization.types.max_tier_outcome

        out["maxTier"] = capo_appmonetization.types.max_tier_outcome.serialize_json(
            value["max_tier"]
        )
    import capo_appmonetization.types.evaluated_plan_price_list

    out["evaluatedPlanPrices"] = (
        capo_appmonetization.types.evaluated_plan_price_list.serialize_json(
            value["evaluated_plan_prices"]
        )
    )
    return out


def deserialize_json(data: dict) -> PlanOptionsOutcome:
    out: PlanOptionsOutcome = {}  # type: ignore[typeddict-item]
    if data.get("preferenceOutcome") is not None:
        import capo_appmonetization.types.pricing_preference_outcome

        out["preference_outcome"] = (
            capo_appmonetization.types.pricing_preference_outcome.deserialize_json(
                data["preferenceOutcome"]
            )
        )
    else:
        import typing

        out["preference_outcome"] = typing.cast(
            "capo_appmonetization.types.pricing_preference_outcome.PricingPreferenceOutcome",
            "",
        )
    if data.get("freeTier") is not None:
        import capo_appmonetization.types.free_tier_outcome

        out["free_tier"] = (
            capo_appmonetization.types.free_tier_outcome.deserialize_json(
                data["freeTier"]
            )
        )
    if data.get("maxTier") is not None:
        import capo_appmonetization.types.max_tier_outcome

        out["max_tier"] = capo_appmonetization.types.max_tier_outcome.deserialize_json(
            data["maxTier"]
        )
    if data.get("evaluatedPlanPrices") is not None:
        import capo_appmonetization.types.evaluated_plan_price_list

        out["evaluated_plan_prices"] = (
            capo_appmonetization.types.evaluated_plan_price_list.deserialize_json(
                data["evaluatedPlanPrices"]
            )
        )
    else:
        out["evaluated_plan_prices"] = []
    return out
