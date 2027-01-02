"""Generated from Smithy shape ``com.amazonaws.configservice#RecordingModeOverrides``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.recording_mode_override

RecordingModeOverrides: TypeAlias = list[
    "capo_config_service.types.recording_mode_override.RecordingModeOverride"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecordingModeOverrides) -> list:
    import capo_config_service.types.recording_mode_override

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.recording_mode_override._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> RecordingModeOverrides:
    import capo_config_service.types.recording_mode_override

    out: RecordingModeOverrides = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.recording_mode_override._deserialize_aws_json_1_1(
                item
            )
        )
    return out
