"""Generated from Smithy shape ``com.amazonaws.configservice#RecordingModeResourceTypesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.resource_type

RecordingModeResourceTypesList: TypeAlias = list[
    "capo_config_service.types.resource_type.ResourceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecordingModeResourceTypesList) -> list:
    import capo_config_service.types.resource_type

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.resource_type._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> RecordingModeResourceTypesList:
    import capo_config_service.types.resource_type

    out: RecordingModeResourceTypesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.resource_type._deserialize_aws_json_1_1(item)
        )
    return out
