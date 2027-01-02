"""Generated from Smithy shape ``com.amazonaws.quicksight#SnapshotAnonymousUserList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.snapshot_anonymous_user

SnapshotAnonymousUserList: TypeAlias = list[
    "capo_quicksight.types.snapshot_anonymous_user.SnapshotAnonymousUser"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SnapshotAnonymousUserList) -> list:
    import capo_quicksight.types.snapshot_anonymous_user

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.snapshot_anonymous_user._serialize_json(item))
    return out


def _redact_sensitive(value: SnapshotAnonymousUserList) -> list[Any]:
    import capo_quicksight.types.snapshot_anonymous_user

    return [
        capo_quicksight.types.snapshot_anonymous_user._redact_sensitive(item)
        for item in value
    ]
