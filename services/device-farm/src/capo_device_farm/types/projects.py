"""Generated from Smithy shape ``com.amazonaws.devicefarm#Projects``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.project

Projects: TypeAlias = list["capo_device_farm.types.project.Project"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Projects:
    import capo_device_farm.types.project

    out: Projects = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.project._deserialize_aws_json_1_1(item))
    return out
