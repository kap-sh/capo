"""Generated from Smithy shape ``com.amazonaws.mturk#BonusPaymentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.bonus_payment

BonusPaymentList: TypeAlias = list["capo_mturk.types.bonus_payment.BonusPayment"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BonusPaymentList:
    import capo_mturk.types.bonus_payment

    out: BonusPaymentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mturk.types.bonus_payment._deserialize_aws_json_1_1(item))
    return out
