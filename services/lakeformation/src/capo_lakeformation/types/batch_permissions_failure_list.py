"""Generated from Smithy shape ``com.amazonaws.lakeformation#BatchPermissionsFailureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.batch_permissions_failure_entry

BatchPermissionsFailureList: TypeAlias = list[
    "capo_lakeformation.types.batch_permissions_failure_entry.BatchPermissionsFailureEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchPermissionsFailureList:
    import capo_lakeformation.types.batch_permissions_failure_entry

    out: BatchPermissionsFailureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lakeformation.types.batch_permissions_failure_entry._deserialize_json(
                item
            )
        )
    return out
