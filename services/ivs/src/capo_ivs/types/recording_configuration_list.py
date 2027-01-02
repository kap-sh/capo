"""Generated from Smithy shape ``com.amazonaws.ivs#RecordingConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.recording_configuration_summary

RecordingConfigurationList: TypeAlias = list[
    "capo_ivs.types.recording_configuration_summary.RecordingConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecordingConfigurationList:
    import capo_ivs.types.recording_configuration_summary

    out: RecordingConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ivs.types.recording_configuration_summary._deserialize_json(item)
        )
    return out
