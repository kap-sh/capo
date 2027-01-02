"""Generated from Smithy shape ``com.amazonaws.medialive#MultiplexPacketIdentifiersMapping``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.multiplex_program_packet_identifiers_map

MultiplexPacketIdentifiersMapping: TypeAlias = dict[
    "capo_medialive.types.__string.__string",
    "capo_medialive.types.multiplex_program_packet_identifiers_map.MultiplexProgramPacketIdentifiersMap",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: MultiplexPacketIdentifiersMapping) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_medialive.types.multiplex_program_packet_identifiers_map

        out[key] = (
            capo_medialive.types.multiplex_program_packet_identifiers_map._serialize_json(
                value
            )
        )
    return out
