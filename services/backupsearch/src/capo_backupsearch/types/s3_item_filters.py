"""Generated from Smithy shape ``com.amazonaws.backupsearch#S3ItemFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backupsearch.types.s3_item_filter

S3ItemFilters: TypeAlias = list["capo_backupsearch.types.s3_item_filter.S3ItemFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: S3ItemFilters) -> list:
    import capo_backupsearch.types.s3_item_filter

    out: list = []
    for item in value:
        out.append(capo_backupsearch.types.s3_item_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> S3ItemFilters:
    import capo_backupsearch.types.s3_item_filter

    out: S3ItemFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backupsearch.types.s3_item_filter._deserialize_json(item))
    return out
