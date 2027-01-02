"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfChannelPipelineIdToRestart``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.channel_pipeline_id_to_restart

__listOfChannelPipelineIdToRestart: TypeAlias = list[
    "capo_medialive.types.channel_pipeline_id_to_restart.ChannelPipelineIdToRestart"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfChannelPipelineIdToRestart) -> list:
    import capo_medialive.types.channel_pipeline_id_to_restart

    out: list = []
    for item in value:
        out.append(
            capo_medialive.types.channel_pipeline_id_to_restart._serialize_json(item)
        )
    return out
