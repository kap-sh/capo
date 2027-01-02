"""Generated from Smithy shape ``com.amazonaws.redshift#SnapshotSortingEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift.types.snapshot_sorting_entity

SnapshotSortingEntityList: TypeAlias = list[
    "capo_redshift.types.snapshot_sorting_entity.SnapshotSortingEntity"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: SnapshotSortingEntityList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_redshift.types.snapshot_sorting_entity

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_redshift.types.snapshot_sorting_entity._serialize_query(
            item, pairs, f"{prefix}.SnapshotSortingEntity.{n}"
        )


def _serialize_query_flat(
    value: SnapshotSortingEntityList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_redshift.types.snapshot_sorting_entity

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_redshift.types.snapshot_sorting_entity._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
