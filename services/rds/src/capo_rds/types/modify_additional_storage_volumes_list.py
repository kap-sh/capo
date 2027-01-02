"""Generated from Smithy shape ``com.amazonaws.rds#ModifyAdditionalStorageVolumesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.modify_additional_storage_volume

ModifyAdditionalStorageVolumesList: TypeAlias = list[
    "capo_rds.types.modify_additional_storage_volume.ModifyAdditionalStorageVolume"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyAdditionalStorageVolumesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.modify_additional_storage_volume

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.modify_additional_storage_volume._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ModifyAdditionalStorageVolumesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.modify_additional_storage_volume

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.modify_additional_storage_volume._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
