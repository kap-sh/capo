"""Generated from Smithy shape ``com.amazonaws.mturk#HITLayoutParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.hit_layout_parameter

HITLayoutParameterList: TypeAlias = list[
    "capo_mturk.types.hit_layout_parameter.HITLayoutParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HITLayoutParameterList) -> list:
    import capo_mturk.types.hit_layout_parameter

    out: list = []
    for item in value:
        out.append(capo_mturk.types.hit_layout_parameter._serialize_aws_json_1_1(item))
    return out
