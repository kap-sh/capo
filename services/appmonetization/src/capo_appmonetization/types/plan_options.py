"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanOptions``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.plan_inclusion
    import capo_appmonetization.types.plan_price_list
    import capo_appmonetization.types.pricing_model
    import capo_appmonetization.types.published_price


class PlanOptions(TypedDict, closed=True):
    pricing_model_preference: NotRequired[
        "capo_appmonetization.types.pricing_model.PricingModel"
    ]
    """Pricing model to use instead of letting the service choose. `planOptions.preferenceOutcome` in the response says whether it was used. Absent: the service chooses (`preferenceOutcome` NOT_REQUESTED). PER_USE_SPLIT needs two or more actions. PER_USE or PER_USE_SPLIT with `freeTierInclusion`, `maxTierInclusion` or `annualPlanInclusion` INCLUDE is rejected, and so is FLAT with `freeTierInclusion` INCLUDE."""
    free_tier_inclusion: NotRequired[
        "capo_appmonetization.types.plan_inclusion.PlanInclusion"
    ]
    """Whether to include a Free plan. Absent: the segment's default, which considers a Free plan for CONSUMER and PROSUMER and not for ENTERPRISE; with a `pricingModelPreference`, a Free plan is considered only for TIERED. INCLUDE with no `pricingModelPreference` limits the choice to TIERED; INCLUDE with a PER_USE, PER_USE_SPLIT or FLAT preference is rejected. The response's `planOptions.freeTier` gives the outcome."""
    max_tier_inclusion: NotRequired[
        "capo_appmonetization.types.plan_inclusion.PlanInclusion"
    ]
    """Whether to include a Max plan for heavy users. On the default menu for CONSUMER and PROSUMER; for ENTERPRISE only when this is INCLUDE. Only with a value estimate: when no action has a value basis (`minutesSaved`, `moneySaved` or `valuePerUse`) and there is no experiential estimate (see `valueKind`), the price is cost-based and this is ignored, with no error: the response has no Max plan and no `planOptions.maxTier` outcome. A Max plan goes with a TIERED or FLAT model, never PER_USE or PER_USE_SPLIT: INCLUDE with a PER_USE or PER_USE_SPLIT preference is rejected, and a per-use model the service chooses has no Max plan. Absent, for CONSUMER and PROSUMER: a TIERED recommendation includes it unless it would clearly lower the modeled profit or almost no paying customer would move up to it; a FLAT one includes it only when it improves the recommendation. Absent, for ENTERPRISE: no Max plan. A TIERED Max is unlimited (`includedQuantity` 1,000,000,000 with NO_OVERAGE_THROTTLE) unless its buyers' usage would cost too much of the Max price; then it has an allowance and overage. A FLAT Max always has an allowance."""
    annual_plan_inclusion: NotRequired[
        "capo_appmonetization.types.plan_inclusion.PlanInclusion"
    ]
    """Whether to add an annual plan (`Annual`). Absent: it is added when a subscription (FLAT or TIERED) is recommended, without changing the pricing model, unless every action is used less than once a month on average (`typicalMonthlyUsage` below 1). INCLUDE adds it at any usage and, when the request sends no `pricingModelPreference`, also limits the choice to subscriptions; INCLUDE with a PER_USE or PER_USE_SPLIT preference is rejected. EXCLUDE leaves it out."""
    credit_pack_inclusion: NotRequired[
        "capo_appmonetization.types.plan_inclusion.PlanInclusion"
    ]
    """Whether to add one-time credit packs alongside the plans, the response's `creditPacks`. Absent: EXCLUDE. INCLUDE is allowed with every pricing model, per-use included."""
    plan_prices: NotRequired["capo_appmonetization.types.plan_price_list.PlanPriceList"]
    """Prices to evaluate instead of the recommended ones, one per plan. Each is evaluated against the same modeled demand and returned in `planOptions.evaluatedPlanPrices`, with the recommended plans and credit packs rebuilt at that price; the recommendation itself does not change. A `pro` price is evaluated with the Max plan as recommended; when that Max would sit too close to the `pro` price, Max is re-priced or left out, as the recommendation does when it moves Pro, and the rendered text says which. A `max` price in the same request does not change this, so a `pro` item is the same as for that `pro` price alone. A `max` price must be above Pro's price, and is evaluated with this request's `pro` price if it has one. Absent: none, and `planOptions.evaluatedPlanPrices` is empty."""
    published_price: NotRequired[
        "capo_appmonetization.types.published_price.PublishedPrice"
    ]
    """Your current or intended monthly price, in USD (another currencyCode is rejected). Shown for comparison, except when no action has a value basis and no comparables are used: then it is the recommended price, raised to cost to serve at the lowest margin in `costs.margins` (0, which is cost, when margins are omitted) when it is below that. Absent: no price is shown for comparison, and the price comes from the value estimate, comparables or cost."""


# --- restJson1 ser/de ---
def serialize_json(value: PlanOptions) -> dict:
    out: dict = {}
    if "pricing_model_preference" in value:
        import capo_appmonetization.types.pricing_model

        out["pricingModelPreference"] = (
            capo_appmonetization.types.pricing_model.serialize_json(
                value["pricing_model_preference"]
            )
        )
    if "free_tier_inclusion" in value:
        import capo_appmonetization.types.plan_inclusion

        out["freeTierInclusion"] = (
            capo_appmonetization.types.plan_inclusion.serialize_json(
                value["free_tier_inclusion"]
            )
        )
    if "max_tier_inclusion" in value:
        import capo_appmonetization.types.plan_inclusion

        out["maxTierInclusion"] = (
            capo_appmonetization.types.plan_inclusion.serialize_json(
                value["max_tier_inclusion"]
            )
        )
    if "annual_plan_inclusion" in value:
        import capo_appmonetization.types.plan_inclusion

        out["annualPlanInclusion"] = (
            capo_appmonetization.types.plan_inclusion.serialize_json(
                value["annual_plan_inclusion"]
            )
        )
    if "credit_pack_inclusion" in value:
        import capo_appmonetization.types.plan_inclusion

        out["creditPackInclusion"] = (
            capo_appmonetization.types.plan_inclusion.serialize_json(
                value["credit_pack_inclusion"]
            )
        )
    if "plan_prices" in value:
        import capo_appmonetization.types.plan_price_list

        out["planPrices"] = capo_appmonetization.types.plan_price_list.serialize_json(
            value["plan_prices"]
        )
    if "published_price" in value:
        import capo_appmonetization.types.published_price

        out["publishedPrice"] = (
            capo_appmonetization.types.published_price.serialize_json(
                value["published_price"]
            )
        )
    return out


def deserialize_json(data: dict) -> PlanOptions:
    out: PlanOptions = {}  # type: ignore[typeddict-item]
    if data.get("pricingModelPreference") is not None:
        import capo_appmonetization.types.pricing_model

        out["pricing_model_preference"] = (
            capo_appmonetization.types.pricing_model.deserialize_json(
                data["pricingModelPreference"]
            )
        )
    if data.get("freeTierInclusion") is not None:
        import capo_appmonetization.types.plan_inclusion

        out["free_tier_inclusion"] = (
            capo_appmonetization.types.plan_inclusion.deserialize_json(
                data["freeTierInclusion"]
            )
        )
    if data.get("maxTierInclusion") is not None:
        import capo_appmonetization.types.plan_inclusion

        out["max_tier_inclusion"] = (
            capo_appmonetization.types.plan_inclusion.deserialize_json(
                data["maxTierInclusion"]
            )
        )
    if data.get("annualPlanInclusion") is not None:
        import capo_appmonetization.types.plan_inclusion

        out["annual_plan_inclusion"] = (
            capo_appmonetization.types.plan_inclusion.deserialize_json(
                data["annualPlanInclusion"]
            )
        )
    if data.get("creditPackInclusion") is not None:
        import capo_appmonetization.types.plan_inclusion

        out["credit_pack_inclusion"] = (
            capo_appmonetization.types.plan_inclusion.deserialize_json(
                data["creditPackInclusion"]
            )
        )
    if data.get("planPrices") is not None:
        import capo_appmonetization.types.plan_price_list

        out["plan_prices"] = (
            capo_appmonetization.types.plan_price_list.deserialize_json(
                data["planPrices"]
            )
        )
    if data.get("publishedPrice") is not None:
        import capo_appmonetization.types.published_price

        out["published_price"] = (
            capo_appmonetization.types.published_price.deserialize_json(
                data["publishedPrice"]
            )
        )
    return out


def redact_sensitive(value: PlanOptions) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "plan_prices" in value:
        import capo_appmonetization.types.plan_price_list

        out["plan_prices"] = (
            capo_appmonetization.types.plan_price_list.redact_sensitive(
                value["plan_prices"]
            )
        )
    if "published_price" in value:
        out["published_price"] = "*** Sensitive Data Redacted ***"
    return out
