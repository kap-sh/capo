"""Generated from Smithy shape ``com.amazonaws.pcs#CgroupCustomSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pcs.types.cgroup_custom_setting

CgroupCustomSettings: TypeAlias = list[
    "capo_pcs.types.cgroup_custom_setting.CgroupCustomSetting"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CgroupCustomSettings) -> list:
    import capo_pcs.types.cgroup_custom_setting

    out: list = []
    for item in value:
        out.append(capo_pcs.types.cgroup_custom_setting._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> CgroupCustomSettings:
    import capo_pcs.types.cgroup_custom_setting

    out: CgroupCustomSettings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pcs.types.cgroup_custom_setting._deserialize_aws_json_1_0(item))
    return out
