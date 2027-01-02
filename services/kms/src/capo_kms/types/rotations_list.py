"""Generated from Smithy shape ``com.amazonaws.kms#RotationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kms.types.rotations_list_entry

RotationsList: TypeAlias = list[
    "capo_kms.types.rotations_list_entry.RotationsListEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RotationsList:
    import capo_kms.types.rotations_list_entry

    out: RotationsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kms.types.rotations_list_entry._deserialize_aws_json_1_1(item))
    return out
