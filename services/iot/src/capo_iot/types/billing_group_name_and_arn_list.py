"""Generated from Smithy shape ``com.amazonaws.iot#BillingGroupNameAndArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.group_name_and_arn

BillingGroupNameAndArnList: TypeAlias = list[
    "capo_iot.types.group_name_and_arn.GroupNameAndArn"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BillingGroupNameAndArnList:
    import capo_iot.types.group_name_and_arn

    out: BillingGroupNameAndArnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.group_name_and_arn._deserialize_json(item))
    return out
