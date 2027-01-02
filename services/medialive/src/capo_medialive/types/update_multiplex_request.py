"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateMultiplexRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.multiplex_packet_identifiers_mapping
    import capo_medialive.types.multiplex_settings


class UpdateMultiplexRequest(TypedDict, closed=True):
    multiplex_id: "capo_medialive.types.__string.__string"
    """ID of the multiplex to update."""
    multiplex_settings: NotRequired[
        "capo_medialive.types.multiplex_settings.MultiplexSettings"
    ]
    """The new settings for a multiplex."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """Name of the multiplex."""
    packet_identifiers_mapping: NotRequired[
        "capo_medialive.types.multiplex_packet_identifiers_mapping.MultiplexPacketIdentifiersMapping"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateMultiplexRequest) -> dict:
    out: dict = {}
    if "multiplex_settings" in value:
        import capo_medialive.types.multiplex_settings

        out["multiplexSettings"] = (
            capo_medialive.types.multiplex_settings._serialize_json(
                value["multiplex_settings"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    if "packet_identifiers_mapping" in value:
        import capo_medialive.types.multiplex_packet_identifiers_mapping

        out["packetIdentifiersMapping"] = (
            capo_medialive.types.multiplex_packet_identifiers_mapping._serialize_json(
                value["packet_identifiers_mapping"]
            )
        )
    return out
