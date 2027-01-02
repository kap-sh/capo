"""Generated from Smithy shape ``com.amazonaws.medialive#ChannelPipelineIdToRestart``."""

from typing import Literal, TypeAlias

"""Property of RestartChannelPipelinesRequest"""
ChannelPipelineIdToRestart: TypeAlias = Literal[
    "PIPELINE_0",
    "PIPELINE_1",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelPipelineIdToRestart) -> str:
    return value
