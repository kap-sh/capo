"""Generated from Smithy shape ``com.amazonaws.quicksight#AnonymousUserSnapshotJobResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.anonymous_user_snapshot_job_result

AnonymousUserSnapshotJobResultList: TypeAlias = list[
    "capo_quicksight.types.anonymous_user_snapshot_job_result.AnonymousUserSnapshotJobResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnonymousUserSnapshotJobResultList:
    import capo_quicksight.types.anonymous_user_snapshot_job_result

    out: AnonymousUserSnapshotJobResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.anonymous_user_snapshot_job_result._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AnonymousUserSnapshotJobResultList) -> list[Any]:
    import capo_quicksight.types.anonymous_user_snapshot_job_result

    return [
        capo_quicksight.types.anonymous_user_snapshot_job_result._redact_sensitive(item)
        for item in value
    ]
