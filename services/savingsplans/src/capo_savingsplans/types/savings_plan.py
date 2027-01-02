"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlan``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.amount
    import capo_savingsplans.types.currency_code
    import capo_savingsplans.types.ec2_instance_family
    import capo_savingsplans.types.region
    import capo_savingsplans.types.savings_plan_arn
    import capo_savingsplans.types.savings_plan_id
    import capo_savingsplans.types.savings_plan_offering_id
    import capo_savingsplans.types.savings_plan_payment_option
    import capo_savingsplans.types.savings_plan_product_type_list
    import capo_savingsplans.types.savings_plan_state
    import capo_savingsplans.types.savings_plan_type
    import capo_savingsplans.types.string
    import capo_savingsplans.types.tag_map
    import capo_savingsplans.types.term_duration_in_seconds


class SavingsPlan(TypedDict, closed=True):
    offering_id: NotRequired[
        "capo_savingsplans.types.savings_plan_offering_id.SavingsPlanOfferingId"
    ]
    """<p>The ID of the offering.</p>"""
    savings_plan_id: NotRequired[
        "capo_savingsplans.types.savings_plan_id.SavingsPlanId"
    ]
    """<p>The ID of the Savings Plan.</p>"""
    savings_plan_arn: NotRequired[
        "capo_savingsplans.types.savings_plan_arn.SavingsPlanArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Savings Plan.</p>"""
    description: NotRequired["capo_savingsplans.types.string.String"]
    """<p>The description.</p>"""
    start: NotRequired["capo_savingsplans.types.string.String"]
    """<p>The start time.</p>"""
    end: NotRequired["capo_savingsplans.types.string.String"]
    """<p>The end time.</p>"""
    state: NotRequired["capo_savingsplans.types.savings_plan_state.SavingsPlanState"]
    """<p>The current state.</p>"""
    region: NotRequired["capo_savingsplans.types.region.Region"]
    """<p>The Amazon Web Services Region.</p>"""
    ec2_instance_family: NotRequired[
        "capo_savingsplans.types.ec2_instance_family.EC2InstanceFamily"
    ]
    """<p>The EC2 instance family.</p>"""
    savings_plan_type: NotRequired[
        "capo_savingsplans.types.savings_plan_type.SavingsPlanType"
    ]
    """<p>The plan type.</p>"""
    payment_option: NotRequired[
        "capo_savingsplans.types.savings_plan_payment_option.SavingsPlanPaymentOption"
    ]
    """<p>The payment option.</p>"""
    product_types: NotRequired[
        "capo_savingsplans.types.savings_plan_product_type_list.SavingsPlanProductTypeList"
    ]
    """<p>The product types.</p>"""
    currency: NotRequired["capo_savingsplans.types.currency_code.CurrencyCode"]
    """<p>The currency.</p>"""
    commitment: NotRequired["capo_savingsplans.types.amount.Amount"]
    """<p>The hourly commitment amount in the specified currency.</p>"""
    upfront_payment_amount: NotRequired["capo_savingsplans.types.amount.Amount"]
    """<p>The up-front payment amount.</p>"""
    recurring_payment_amount: NotRequired["capo_savingsplans.types.amount.Amount"]
    """<p>The recurring payment amount.</p>"""
    term_duration_in_seconds: (
        "capo_savingsplans.types.term_duration_in_seconds.TermDurationInSeconds"
    )
    """<p>The duration of the term, in seconds.</p>"""
    tags: NotRequired["capo_savingsplans.types.tag_map.TagMap"]
    """<p>One or more tags.</p>"""
    returnable_until: NotRequired["capo_savingsplans.types.string.String"]
    """<p>The time until when a return for the Savings Plan can be requested. If the Savings Plan is not returnable, the field reflects the Savings Plans start time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SavingsPlan:
    out: SavingsPlan = {}  # type: ignore[typeddict-item]
    if data.get("offeringId") is not None:
        out["offering_id"] = data["offeringId"]
    if data.get("savingsPlanId") is not None:
        out["savings_plan_id"] = data["savingsPlanId"]
    if data.get("savingsPlanArn") is not None:
        out["savings_plan_arn"] = data["savingsPlanArn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("start") is not None:
        out["start"] = data["start"]
    if data.get("end") is not None:
        out["end"] = data["end"]
    if data.get("state") is not None:
        import capo_savingsplans.types.savings_plan_state

        out["state"] = capo_savingsplans.types.savings_plan_state._deserialize_json(
            data["state"]
        )
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("ec2InstanceFamily") is not None:
        out["ec2_instance_family"] = data["ec2InstanceFamily"]
    if data.get("savingsPlanType") is not None:
        import capo_savingsplans.types.savings_plan_type

        out["savings_plan_type"] = (
            capo_savingsplans.types.savings_plan_type._deserialize_json(
                data["savingsPlanType"]
            )
        )
    if data.get("paymentOption") is not None:
        import capo_savingsplans.types.savings_plan_payment_option

        out["payment_option"] = (
            capo_savingsplans.types.savings_plan_payment_option._deserialize_json(
                data["paymentOption"]
            )
        )
    if data.get("productTypes") is not None:
        import capo_savingsplans.types.savings_plan_product_type_list

        out["product_types"] = (
            capo_savingsplans.types.savings_plan_product_type_list._deserialize_json(
                data["productTypes"]
            )
        )
    if data.get("currency") is not None:
        import capo_savingsplans.types.currency_code

        out["currency"] = capo_savingsplans.types.currency_code._deserialize_json(
            data["currency"]
        )
    if data.get("commitment") is not None:
        out["commitment"] = data["commitment"]
    if data.get("upfrontPaymentAmount") is not None:
        out["upfront_payment_amount"] = data["upfrontPaymentAmount"]
    if data.get("recurringPaymentAmount") is not None:
        out["recurring_payment_amount"] = data["recurringPaymentAmount"]
    if data.get("termDurationInSeconds") is not None:
        out["term_duration_in_seconds"] = data["termDurationInSeconds"]
    else:
        out["term_duration_in_seconds"] = 0
    if data.get("tags") is not None:
        import capo_savingsplans.types.tag_map

        out["tags"] = capo_savingsplans.types.tag_map._deserialize_json(data["tags"])
    if data.get("returnableUntil") is not None:
        out["returnable_until"] = data["returnableUntil"]
    return out
