"""Generated from Smithy shape ``com.amazonaws.ecs#Settings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.setting

Settings: TypeAlias = list["capo_ecs.types.setting.Setting"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Settings:
    import capo_ecs.types.setting

    out: Settings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.setting._deserialize_aws_json_1_1(item))
    return out
