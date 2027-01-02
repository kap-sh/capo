"""Generated from Smithy shape ``com.amazonaws.devicefarm#Artifacts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.artifact

Artifacts: TypeAlias = list["capo_device_farm.types.artifact.Artifact"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Artifacts:
    import capo_device_farm.types.artifact

    out: Artifacts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.artifact._deserialize_aws_json_1_1(item))
    return out
