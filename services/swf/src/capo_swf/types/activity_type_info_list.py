"""Generated from Smithy shape ``com.amazonaws.swf#ActivityTypeInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_swf.types.activity_type_info

ActivityTypeInfoList: TypeAlias = list[
    "capo_swf.types.activity_type_info.ActivityTypeInfo"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ActivityTypeInfoList:
    import capo_swf.types.activity_type_info

    out: ActivityTypeInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_swf.types.activity_type_info._deserialize_aws_json_1_0(item))
    return out
