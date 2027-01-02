"""Generated from Smithy shape ``com.amazonaws.backupsearch#EBSItemFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backupsearch.types.ebs_item_filter

EBSItemFilters: TypeAlias = list[
    "capo_backupsearch.types.ebs_item_filter.EBSItemFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EBSItemFilters) -> list:
    import capo_backupsearch.types.ebs_item_filter

    out: list = []
    for item in value:
        out.append(capo_backupsearch.types.ebs_item_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EBSItemFilters:
    import capo_backupsearch.types.ebs_item_filter

    out: EBSItemFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backupsearch.types.ebs_item_filter._deserialize_json(item))
    return out
