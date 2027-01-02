"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOfferingRate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.parent_savings_plan_offering
    import capo_savingsplans.types.savings_plan_offering_rate_property_list
    import capo_savingsplans.types.savings_plan_product_type
    import capo_savingsplans.types.savings_plan_rate_operation
    import capo_savingsplans.types.savings_plan_rate_price_per_unit
    import capo_savingsplans.types.savings_plan_rate_service_code
    import capo_savingsplans.types.savings_plan_rate_unit
    import capo_savingsplans.types.savings_plan_rate_usage_type


class SavingsPlanOfferingRate(TypedDict, closed=True):
    savings_plan_offering: NotRequired[
        "capo_savingsplans.types.parent_savings_plan_offering.ParentSavingsPlanOffering"
    ]
    """<p>The Savings Plan offering.</p>"""
    rate: NotRequired[
        "capo_savingsplans.types.savings_plan_rate_price_per_unit.SavingsPlanRatePricePerUnit"
    ]
    """<p>The Savings Plan rate.</p>"""
    unit: NotRequired[
        "capo_savingsplans.types.savings_plan_rate_unit.SavingsPlanRateUnit"
    ]
    """<p>The unit.</p>"""
    product_type: NotRequired[
        "capo_savingsplans.types.savings_plan_product_type.SavingsPlanProductType"
    ]
    """<p>The product type.</p>"""
    service_code: NotRequired[
        "capo_savingsplans.types.savings_plan_rate_service_code.SavingsPlanRateServiceCode"
    ]
    """<p>The service.</p>"""
    usage_type: NotRequired[
        "capo_savingsplans.types.savings_plan_rate_usage_type.SavingsPlanRateUsageType"
    ]
    """<p>The usage details of the line item in the billing report.</p>"""
    operation: NotRequired[
        "capo_savingsplans.types.savings_plan_rate_operation.SavingsPlanRateOperation"
    ]
    """<p>The specific Amazon Web Services operation for the line item in the billing report.</p>"""
    properties: NotRequired[
        "capo_savingsplans.types.savings_plan_offering_rate_property_list.SavingsPlanOfferingRatePropertyList"
    ]
    """<p>The properties.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SavingsPlanOfferingRate:
    out: SavingsPlanOfferingRate = {}  # type: ignore[typeddict-item]
    if data.get("savingsPlanOffering") is not None:
        import capo_savingsplans.types.parent_savings_plan_offering

        out["savings_plan_offering"] = (
            capo_savingsplans.types.parent_savings_plan_offering._deserialize_json(
                data["savingsPlanOffering"]
            )
        )
    if data.get("rate") is not None:
        out["rate"] = data["rate"]
    if data.get("unit") is not None:
        import capo_savingsplans.types.savings_plan_rate_unit

        out["unit"] = capo_savingsplans.types.savings_plan_rate_unit._deserialize_json(
            data["unit"]
        )
    if data.get("productType") is not None:
        import capo_savingsplans.types.savings_plan_product_type

        out["product_type"] = (
            capo_savingsplans.types.savings_plan_product_type._deserialize_json(
                data["productType"]
            )
        )
    if data.get("serviceCode") is not None:
        import capo_savingsplans.types.savings_plan_rate_service_code

        out["service_code"] = (
            capo_savingsplans.types.savings_plan_rate_service_code._deserialize_json(
                data["serviceCode"]
            )
        )
    if data.get("usageType") is not None:
        out["usage_type"] = data["usageType"]
    if data.get("operation") is not None:
        out["operation"] = data["operation"]
    if data.get("properties") is not None:
        import capo_savingsplans.types.savings_plan_offering_rate_property_list

        out["properties"] = (
            capo_savingsplans.types.savings_plan_offering_rate_property_list._deserialize_json(
                data["properties"]
            )
        )
    return out
