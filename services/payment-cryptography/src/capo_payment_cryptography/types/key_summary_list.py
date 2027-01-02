"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payment_cryptography.types.key_summary

KeySummaryList: TypeAlias = list[
    "capo_payment_cryptography.types.key_summary.KeySummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> KeySummaryList:
    import capo_payment_cryptography.types.key_summary

    out: KeySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_payment_cryptography.types.key_summary._deserialize_aws_json_1_0(item)
        )
    return out
