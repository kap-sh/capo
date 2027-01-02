"""Generated from Smithy shape ``com.amazonaws.evs#InstanceTypeEsxVersionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.instance_type_esx_versions_info

InstanceTypeEsxVersionsList: TypeAlias = list[
    "capo_evs.types.instance_type_esx_versions_info.InstanceTypeEsxVersionsInfo"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InstanceTypeEsxVersionsList:
    import capo_evs.types.instance_type_esx_versions_info

    out: InstanceTypeEsxVersionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_evs.types.instance_type_esx_versions_info._deserialize_aws_json_1_0(
                item
            )
        )
    return out
