"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#TrainedModelExportReceiverMembers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.trained_model_export_receiver_member

TrainedModelExportReceiverMembers: TypeAlias = list[
    "capo_cleanroomsml.types.trained_model_export_receiver_member.TrainedModelExportReceiverMember"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TrainedModelExportReceiverMembers) -> list:
    import capo_cleanroomsml.types.trained_model_export_receiver_member

    out: list = []
    for item in value:
        out.append(
            capo_cleanroomsml.types.trained_model_export_receiver_member._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> TrainedModelExportReceiverMembers:
    import capo_cleanroomsml.types.trained_model_export_receiver_member

    out: TrainedModelExportReceiverMembers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.trained_model_export_receiver_member._deserialize_json(
                item
            )
        )
    return out
