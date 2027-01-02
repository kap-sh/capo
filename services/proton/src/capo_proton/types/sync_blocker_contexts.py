"""Generated from Smithy shape ``com.amazonaws.proton#SyncBlockerContexts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_proton.types.sync_blocker_context

SyncBlockerContexts: TypeAlias = list[
    "capo_proton.types.sync_blocker_context.SyncBlockerContext"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SyncBlockerContexts:
    import capo_proton.types.sync_blocker_context

    out: SyncBlockerContexts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_proton.types.sync_blocker_context._deserialize_aws_json_1_0(item)
        )
    return out
