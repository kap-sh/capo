"""Generated from Smithy shape ``com.amazonaws.emr#CancelStepsInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.cancel_steps_info

CancelStepsInfoList: TypeAlias = list[
    "capo_emr.types.cancel_steps_info.CancelStepsInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CancelStepsInfoList:
    import capo_emr.types.cancel_steps_info

    out: CancelStepsInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.cancel_steps_info._deserialize_aws_json_1_1(item))
    return out
