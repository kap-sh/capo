"""Generated from Smithy shape ``com.amazonaws.efs#DestinationsToCreate``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_efs.types.destination_to_create

DestinationsToCreate: TypeAlias = list[
    "capo_efs.types.destination_to_create.DestinationToCreate"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DestinationsToCreate) -> list:
    import capo_efs.types.destination_to_create

    out: list = []
    for item in value:
        out.append(capo_efs.types.destination_to_create._serialize_json(item))
    return out
