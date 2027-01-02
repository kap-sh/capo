"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#PaymentScheduleEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.payment_schedule_entry

PaymentScheduleEntryList: TypeAlias = list[
    "capo_marketplace_agreement.types.payment_schedule_entry.PaymentScheduleEntry"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PaymentScheduleEntryList:
    import capo_marketplace_agreement.types.payment_schedule_entry

    out: PaymentScheduleEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.payment_schedule_entry._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PaymentScheduleEntryList:
    import capo_marketplace_agreement.types.payment_schedule_entry

    out: PaymentScheduleEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.payment_schedule_entry._deserialize_cbor(
                item
            )
        )
    return out
