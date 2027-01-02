"""Generated from Smithy shape ``com.amazonaws.devicefarm#RecurringCharges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.recurring_charge

RecurringCharges: TypeAlias = list[
    "capo_device_farm.types.recurring_charge.RecurringCharge"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RecurringCharges:
    import capo_device_farm.types.recurring_charge

    out: RecurringCharges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.recurring_charge._deserialize_aws_json_1_1(item)
        )
    return out
