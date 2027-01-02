"""Generated from Smithy shape ``com.amazonaws.configservice#TagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.tag

TagsList: TypeAlias = list["capo_config_service.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagsList) -> list:
    import capo_config_service.types.tag

    out: list = []
    for item in value:
        out.append(capo_config_service.types.tag._serialize_aws_json_1_1(item))
    return out
