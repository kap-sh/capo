"""Generated from Smithy shape ``com.amazonaws.billingconductor#DisassociateAccountsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.account_id_list
    import capo_billingconductor.types.billing_group_arn


class DisassociateAccountsInput(TypedDict, closed=True):
    arn: "capo_billingconductor.types.billing_group_arn.BillingGroupArn"
    """<p>The Amazon Resource Name (ARN) of the billing group that the array of account IDs will disassociate from. </p>"""
    account_ids: "capo_billingconductor.types.account_id_list.AccountIdList"
    """<p>The array of account IDs to disassociate. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateAccountsInput) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    import capo_billingconductor.types.account_id_list

    out["AccountIds"] = capo_billingconductor.types.account_id_list._serialize_json(
        value["account_ids"]
    )
    return out
