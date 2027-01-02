"""Generated from Smithy shape ``com.amazonaws.quicksight#SnapshotAnonymousUserRedactedList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.snapshot_anonymous_user_redacted

SnapshotAnonymousUserRedactedList: TypeAlias = list[
    "capo_quicksight.types.snapshot_anonymous_user_redacted.SnapshotAnonymousUserRedacted"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SnapshotAnonymousUserRedactedList:
    import capo_quicksight.types.snapshot_anonymous_user_redacted

    out: SnapshotAnonymousUserRedactedList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.snapshot_anonymous_user_redacted._deserialize_json(
                item
            )
        )
    return out
