"""Generated from Smithy shape ``com.amazonaws.iot#ThingGroupNameAndArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.group_name_and_arn

ThingGroupNameAndArnList: TypeAlias = list[
    "capo_iot.types.group_name_and_arn.GroupNameAndArn"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ThingGroupNameAndArnList:
    import capo_iot.types.group_name_and_arn

    out: ThingGroupNameAndArnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.group_name_and_arn.deserialize_json(item))
    return out
