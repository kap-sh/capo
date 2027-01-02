"""Generated from Smithy shape ``com.amazonaws.savingsplans#CreateSavingsPlanRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.amount
    import capo_savingsplans.types.client_token
    import capo_savingsplans.types.date_time
    import capo_savingsplans.types.savings_plan_offering_id
    import capo_savingsplans.types.tag_map


class CreateSavingsPlanRequest(TypedDict, closed=True):
    savings_plan_offering_id: (
        "capo_savingsplans.types.savings_plan_offering_id.SavingsPlanOfferingId"
    )
    """<p>The ID of the offering.</p>"""
    commitment: "capo_savingsplans.types.amount.Amount"
    """<p>The hourly commitment, in the same currency of the <code>savingsPlanOfferingId</code>. This is a value between 0.001 and 1 million. You cannot specify more than five digits after the decimal point.</p>"""
    upfront_payment_amount: NotRequired["capo_savingsplans.types.amount.Amount"]
    """<p>The up-front payment amount. This is a whole number between 50 and 99 percent of the total value of the Savings Plan. This parameter is only supported if the payment option is <code>Partial Upfront</code>.</p>"""
    purchase_time: NotRequired["capo_savingsplans.types.date_time.DateTime"]
    """<p>The purchase time of the Savings Plan in UTC format (YYYY-MM-DDTHH:MM:SSZ).</p>"""
    client_token: NotRequired["capo_savingsplans.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    tags: NotRequired["capo_savingsplans.types.tag_map.TagMap"]
    """<p>One or more tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSavingsPlanRequest) -> dict:
    out: dict = {}
    out["savingsPlanOfferingId"] = value["savings_plan_offering_id"]
    out["commitment"] = value["commitment"]
    if "upfront_payment_amount" in value:
        out["upfrontPaymentAmount"] = value["upfront_payment_amount"]
    if "purchase_time" in value:
        import capo_savingsplans.types.date_time

        out["purchaseTime"] = capo_savingsplans.types.date_time._serialize_json(
            value["purchase_time"]
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_savingsplans.types.tag_map

        out["tags"] = capo_savingsplans.types.tag_map._serialize_json(value["tags"])
    return out
