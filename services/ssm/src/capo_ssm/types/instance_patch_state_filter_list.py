"""Generated from Smithy shape ``com.amazonaws.ssm#InstancePatchStateFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.instance_patch_state_filter

InstancePatchStateFilterList: TypeAlias = list[
    "capo_ssm.types.instance_patch_state_filter.InstancePatchStateFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstancePatchStateFilterList) -> list:
    import capo_ssm.types.instance_patch_state_filter

    out: list = []
    for item in value:
        out.append(
            capo_ssm.types.instance_patch_state_filter._serialize_aws_json_1_1(item)
        )
    return out
