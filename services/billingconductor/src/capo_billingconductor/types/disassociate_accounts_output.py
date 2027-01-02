"""Generated from Smithy shape ``com.amazonaws.billingconductor#DisassociateAccountsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_group_arn


class DisassociateAccountsOutput(TypedDict, closed=True):
    arn: NotRequired["capo_billingconductor.types.billing_group_arn.BillingGroupArn"]
    """<p>The Amazon Resource Name (ARN) of the billing group that the array of account IDs is disassociated from. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateAccountsOutput:
    out: DisassociateAccountsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
