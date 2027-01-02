"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ReceiptsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.receipt

ReceiptsList: TypeAlias = list["capo_ssm_contacts.types.receipt.Receipt"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReceiptsList:
    import capo_ssm_contacts.types.receipt

    out: ReceiptsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_contacts.types.receipt._deserialize_aws_json_1_1(item))
    return out
