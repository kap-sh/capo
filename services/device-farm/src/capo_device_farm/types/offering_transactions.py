"""Generated from Smithy shape ``com.amazonaws.devicefarm#OfferingTransactions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.offering_transaction

OfferingTransactions: TypeAlias = list[
    "capo_device_farm.types.offering_transaction.OfferingTransaction"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OfferingTransactions:
    import capo_device_farm.types.offering_transaction

    out: OfferingTransactions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.offering_transaction._deserialize_aws_json_1_1(item)
        )
    return out
