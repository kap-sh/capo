"""Generated from Smithy shape ``com.amazonaws.proton#RepositorySyncEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_proton.types.repository_sync_event

RepositorySyncEvents: TypeAlias = list[
    "capo_proton.types.repository_sync_event.RepositorySyncEvent"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RepositorySyncEvents:
    import capo_proton.types.repository_sync_event

    out: RepositorySyncEvents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_proton.types.repository_sync_event._deserialize_aws_json_1_0(item)
        )
    return out
