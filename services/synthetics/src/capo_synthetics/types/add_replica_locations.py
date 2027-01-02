"""Generated from Smithy shape ``com.amazonaws.synthetics#AddReplicaLocations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.add_replica_location_input

AddReplicaLocations: TypeAlias = list[
    "capo_synthetics.types.add_replica_location_input.AddReplicaLocationInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AddReplicaLocations) -> list:
    import capo_synthetics.types.add_replica_location_input

    out: list = []
    for item in value:
        out.append(
            capo_synthetics.types.add_replica_location_input._serialize_json(item)
        )
    return out
