"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOffering``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.currency_code
    import capo_savingsplans.types.savings_plan_description
    import capo_savingsplans.types.savings_plan_offering_property_list
    import capo_savingsplans.types.savings_plan_operation
    import capo_savingsplans.types.savings_plan_payment_option
    import capo_savingsplans.types.savings_plan_product_type_list
    import capo_savingsplans.types.savings_plan_service_code
    import capo_savingsplans.types.savings_plan_type
    import capo_savingsplans.types.savings_plan_usage_type
    import capo_savingsplans.types.savings_plans_duration
    import capo_savingsplans.types.uuid


class SavingsPlanOffering(TypedDict, closed=True):
    offering_id: NotRequired["capo_savingsplans.types.uuid.UUID"]
    """<p>The ID of the offering.</p>"""
    product_types: NotRequired[
        "capo_savingsplans.types.savings_plan_product_type_list.SavingsPlanProductTypeList"
    ]
    """<p>The product type.</p>"""
    plan_type: NotRequired["capo_savingsplans.types.savings_plan_type.SavingsPlanType"]
    """<p>The plan type.</p>"""
    description: NotRequired[
        "capo_savingsplans.types.savings_plan_description.SavingsPlanDescription"
    ]
    """<p>The description.</p>"""
    payment_option: NotRequired[
        "capo_savingsplans.types.savings_plan_payment_option.SavingsPlanPaymentOption"
    ]
    """<p>The payment option.</p>"""
    duration_seconds: (
        "capo_savingsplans.types.savings_plans_duration.SavingsPlansDuration"
    )
    """<p>The duration, in seconds.</p>"""
    currency: NotRequired["capo_savingsplans.types.currency_code.CurrencyCode"]
    """<p>The currency.</p>"""
    service_code: NotRequired[
        "capo_savingsplans.types.savings_plan_service_code.SavingsPlanServiceCode"
    ]
    """<p>The service.</p>"""
    usage_type: NotRequired[
        "capo_savingsplans.types.savings_plan_usage_type.SavingsPlanUsageType"
    ]
    """<p>The usage details of the line item in the billing report.</p>"""
    operation: NotRequired[
        "capo_savingsplans.types.savings_plan_operation.SavingsPlanOperation"
    ]
    """<p>The specific Amazon Web Services operation for the line item in the billing report.</p>"""
    properties: NotRequired[
        "capo_savingsplans.types.savings_plan_offering_property_list.SavingsPlanOfferingPropertyList"
    ]
    """<p>The properties.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SavingsPlanOffering:
    out: SavingsPlanOffering = {}  # type: ignore[typeddict-item]
    if data.get("offeringId") is not None:
        out["offering_id"] = data["offeringId"]
    if data.get("productTypes") is not None:
        import capo_savingsplans.types.savings_plan_product_type_list

        out["product_types"] = (
            capo_savingsplans.types.savings_plan_product_type_list._deserialize_json(
                data["productTypes"]
            )
        )
    if data.get("planType") is not None:
        import capo_savingsplans.types.savings_plan_type

        out["plan_type"] = capo_savingsplans.types.savings_plan_type._deserialize_json(
            data["planType"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("paymentOption") is not None:
        import capo_savingsplans.types.savings_plan_payment_option

        out["payment_option"] = (
            capo_savingsplans.types.savings_plan_payment_option._deserialize_json(
                data["paymentOption"]
            )
        )
    if data.get("durationSeconds") is not None:
        out["duration_seconds"] = data["durationSeconds"]
    else:
        out["duration_seconds"] = 0
    if data.get("currency") is not None:
        import capo_savingsplans.types.currency_code

        out["currency"] = capo_savingsplans.types.currency_code._deserialize_json(
            data["currency"]
        )
    if data.get("serviceCode") is not None:
        out["service_code"] = data["serviceCode"]
    if data.get("usageType") is not None:
        out["usage_type"] = data["usageType"]
    if data.get("operation") is not None:
        out["operation"] = data["operation"]
    if data.get("properties") is not None:
        import capo_savingsplans.types.savings_plan_offering_property_list

        out["properties"] = (
            capo_savingsplans.types.savings_plan_offering_property_list._deserialize_json(
                data["properties"]
            )
        )
    return out
