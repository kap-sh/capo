"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeMultiplexProgramResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_multiplex_program_pipeline_detail
    import capo_medialive.types.__string
    import capo_medialive.types.multiplex_program_packet_identifiers_map
    import capo_medialive.types.multiplex_program_settings


class DescribeMultiplexProgramResponse(TypedDict, closed=True):
    channel_id: NotRequired["capo_medialive.types.__string.__string"]
    """The MediaLive channel associated with the program."""
    multiplex_program_settings: NotRequired[
        "capo_medialive.types.multiplex_program_settings.MultiplexProgramSettings"
    ]
    """The settings for this multiplex program."""
    packet_identifiers_map: NotRequired[
        "capo_medialive.types.multiplex_program_packet_identifiers_map.MultiplexProgramPacketIdentifiersMap"
    ]
    """The packet identifier map for this multiplex program."""
    pipeline_details: NotRequired[
        "capo_medialive.types.__list_of_multiplex_program_pipeline_detail.__listOfMultiplexProgramPipelineDetail"
    ]
    """Contains information about the current sources for the specified program in the specified multiplex. Keep in mind that each multiplex pipeline connects to both pipelines in a given source channel (the channel identified by the program). But only one of those channel pipelines is ever active at one time."""
    program_name: NotRequired["capo_medialive.types.__string.__string"]
    """The name of the multiplex program."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeMultiplexProgramResponse:
    out: DescribeMultiplexProgramResponse = {}  # type: ignore[typeddict-item]
    if data.get("channelId") is not None:
        out["channel_id"] = data["channelId"]
    if data.get("multiplexProgramSettings") is not None:
        import capo_medialive.types.multiplex_program_settings

        out["multiplex_program_settings"] = (
            capo_medialive.types.multiplex_program_settings._deserialize_json(
                data["multiplexProgramSettings"]
            )
        )
    if data.get("packetIdentifiersMap") is not None:
        import capo_medialive.types.multiplex_program_packet_identifiers_map

        out["packet_identifiers_map"] = (
            capo_medialive.types.multiplex_program_packet_identifiers_map._deserialize_json(
                data["packetIdentifiersMap"]
            )
        )
    if data.get("pipelineDetails") is not None:
        import capo_medialive.types.__list_of_multiplex_program_pipeline_detail

        out["pipeline_details"] = (
            capo_medialive.types.__list_of_multiplex_program_pipeline_detail._deserialize_json(
                data["pipelineDetails"]
            )
        )
    if data.get("programName") is not None:
        out["program_name"] = data["programName"]
    return out
