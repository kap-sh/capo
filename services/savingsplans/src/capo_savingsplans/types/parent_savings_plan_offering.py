"""Generated from Smithy shape ``com.amazonaws.savingsplans#ParentSavingsPlanOffering``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.currency_code
    import capo_savingsplans.types.savings_plan_description
    import capo_savingsplans.types.savings_plan_payment_option
    import capo_savingsplans.types.savings_plan_type
    import capo_savingsplans.types.savings_plans_duration
    import capo_savingsplans.types.uuid


class ParentSavingsPlanOffering(TypedDict, closed=True):
    offering_id: NotRequired["capo_savingsplans.types.uuid.UUID"]
    """<p>The ID of the offering.</p>"""
    payment_option: NotRequired[
        "capo_savingsplans.types.savings_plan_payment_option.SavingsPlanPaymentOption"
    ]
    """<p>The payment option.</p>"""
    plan_type: NotRequired["capo_savingsplans.types.savings_plan_type.SavingsPlanType"]
    """<p>The plan type.</p>"""
    duration_seconds: (
        "capo_savingsplans.types.savings_plans_duration.SavingsPlansDuration"
    )
    """<p>The duration, in seconds.</p>"""
    currency: NotRequired["capo_savingsplans.types.currency_code.CurrencyCode"]
    """<p>The currency.</p>"""
    plan_description: NotRequired[
        "capo_savingsplans.types.savings_plan_description.SavingsPlanDescription"
    ]
    """<p>The description.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ParentSavingsPlanOffering:
    out: ParentSavingsPlanOffering = {}  # type: ignore[typeddict-item]
    if data.get("offeringId") is not None:
        out["offering_id"] = data["offeringId"]
    if data.get("paymentOption") is not None:
        import capo_savingsplans.types.savings_plan_payment_option

        out["payment_option"] = (
            capo_savingsplans.types.savings_plan_payment_option._deserialize_json(
                data["paymentOption"]
            )
        )
    if data.get("planType") is not None:
        import capo_savingsplans.types.savings_plan_type

        out["plan_type"] = capo_savingsplans.types.savings_plan_type._deserialize_json(
            data["planType"]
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
    if data.get("planDescription") is not None:
        out["plan_description"] = data["planDescription"]
    return out
