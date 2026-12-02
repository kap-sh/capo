"""Generated from Smithy shape ``com.amazonaws.appmonetization#PricingAnalysis``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.model_comparison_list
    import capo_appmonetization.types.pricing_model
    import capo_appmonetization.types.pricing_model_caveat_list


class PricingAnalysis(TypedDict, closed=True):
    model_comparison: (
        "capo_appmonetization.types.model_comparison_list.ModelComparisonList"
    )
    """Modeled outcome of each pricing model compared, under the same modeled demand."""
    pricing_model_caveats: (
        "capo_appmonetization.types.pricing_model_caveat_list.PricingModelCaveatList"
    )
    """Caveats on the comparison of pricing models by modeled profit. Empty when none applies or none was checked (see `PricingModelCaveat`)."""
    friction_alternative: NotRequired[
        "capo_appmonetization.types.pricing_model.PricingModel"
    ]
    """The pricing model the comparison would pick if every pricing model lost the same share of buyers at checkout. Present when `pricingModelCaveats` has CHECKOUT_DROP_OFF."""


# --- restJson1 ser/de ---
def serialize_json(value: PricingAnalysis) -> dict:
    out: dict = {}
    import capo_appmonetization.types.model_comparison_list

    out["modelComparison"] = (
        capo_appmonetization.types.model_comparison_list.serialize_json(
            value["model_comparison"]
        )
    )
    import capo_appmonetization.types.pricing_model_caveat_list

    out["pricingModelCaveats"] = (
        capo_appmonetization.types.pricing_model_caveat_list.serialize_json(
            value["pricing_model_caveats"]
        )
    )
    if "friction_alternative" in value:
        import capo_appmonetization.types.pricing_model

        out["frictionAlternative"] = (
            capo_appmonetization.types.pricing_model.serialize_json(
                value["friction_alternative"]
            )
        )
    return out


def deserialize_json(data: dict) -> PricingAnalysis:
    out: PricingAnalysis = {}  # type: ignore[typeddict-item]
    if data.get("modelComparison") is not None:
        import capo_appmonetization.types.model_comparison_list

        out["model_comparison"] = (
            capo_appmonetization.types.model_comparison_list.deserialize_json(
                data["modelComparison"]
            )
        )
    else:
        out["model_comparison"] = []
    if data.get("pricingModelCaveats") is not None:
        import capo_appmonetization.types.pricing_model_caveat_list

        out["pricing_model_caveats"] = (
            capo_appmonetization.types.pricing_model_caveat_list.deserialize_json(
                data["pricingModelCaveats"]
            )
        )
    else:
        out["pricing_model_caveats"] = []
    if data.get("frictionAlternative") is not None:
        import capo_appmonetization.types.pricing_model

        out["friction_alternative"] = (
            capo_appmonetization.types.pricing_model.deserialize_json(
                data["frictionAlternative"]
            )
        )
    return out
