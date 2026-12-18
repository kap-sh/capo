"""Generated from Smithy shape ``com.amazonaws.medialive#RestartChannelPipelinesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_channel_pipeline_id_to_restart
    import capo_medialive.types.__string


class RestartChannelPipelinesRequest(TypedDict, closed=True):
    channel_id: "capo_medialive.types.__string.__string"
    """ID of channel"""
    pipeline_ids: NotRequired[
        "capo_medialive.types.__list_of_channel_pipeline_id_to_restart.__listOfChannelPipelineIdToRestart"
    ]
    """An array of pipelines to restart in this channel. Format PIPELINE_0 or PIPELINE_1."""


# --- restJson1 ser/de ---
def serialize_json(value: RestartChannelPipelinesRequest) -> dict:
    out: dict = {}
    if "pipeline_ids" in value:
        import capo_medialive.types.__list_of_channel_pipeline_id_to_restart

        out["pipelineIds"] = (
            capo_medialive.types.__list_of_channel_pipeline_id_to_restart.serialize_json(
                value["pipeline_ids"]
            )
        )
    return out


def deserialize_json(data: dict) -> RestartChannelPipelinesRequest:
    out: RestartChannelPipelinesRequest = {}  # type: ignore[typeddict-item]
    if data.get("ChannelId") is not None:
        out["channel_id"] = data["ChannelId"]
    else:
        out["channel_id"] = ""
    if data.get("pipelineIds") is not None:
        import capo_medialive.types.__list_of_channel_pipeline_id_to_restart

        out["pipeline_ids"] = (
            capo_medialive.types.__list_of_channel_pipeline_id_to_restart.deserialize_json(
                data["pipelineIds"]
            )
        )
    return out
